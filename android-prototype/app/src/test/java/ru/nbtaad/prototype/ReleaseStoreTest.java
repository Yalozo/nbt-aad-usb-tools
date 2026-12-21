package ru.nbtaad.prototype;

import org.junit.Test;
import org.json.JSONArray;
import org.json.JSONObject;
import java.nio.file.Files;
import java.io.File;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;
import static org.junit.Assert.*;

public class ReleaseStoreTest {
    @Test public void modernVersionRequiresClusterPlayer() {
        assertFalse(ReleaseStore.requiresPlayer("v1.9.130"));
        assertFalse(ReleaseStore.requiresPlayer("Installer"));
        assertTrue(ReleaseStore.requiresPlayer("v1.9.131"));
        assertTrue(ReleaseStore.requiresPlayer("v1.9.132-6wbhud"));
        assertTrue(ReleaseStore.requiresPlayer("v2.0.0"));
    }

    @Test public void completePlayerReleaseIsLoadedAndVerifiedFromCache() throws Exception {
        byte[] binary = validArchive().get("release/libNbtAad.so");
        byte[] plugin = zip(validArchive());
        Map<String, byte[]> assets = new LinkedHashMap<>();
        assets.put("kombi-player", binary);
        assets.put("nbt-aad", binary);
        assets.put("Releases.zip", plugin);
        assets.put("pf_aa", binary);
        JSONArray entries = new JSONArray();
        for (Map.Entry<String, byte[]> file : assets.entrySet()) {
            entries.put(new JSONObject().put("name", file.getKey()).put("size", file.getValue().length)
                .put("digest", "sha256:" + ReleaseStore.sha256(file.getValue()))
                .put("browser_download_url", "https://github.com/Sq00ky/Supra-iDrive6-Android-Auto/releases/download/v1.9.133/" + file.getKey()));
        }
        JSONObject metadata = new JSONObject().put("tag_name", "v1.9.133")
            .put("published_at", "2026-12-15T00:00:00Z").put("assets", entries);
        ReleaseStore.Release release = new ReleaseStore.Release(metadata);
        File root = Files.createTempDirectory("player-cache").toFile();
        File dir = new File(root, release.id);
        assertTrue(dir.mkdir());
        try {
            for (Map.Entry<String, byte[]> file : assets.entrySet()) Files.write(new File(dir, file.getKey()).toPath(), file.getValue());
            Map<String, byte[]> payload = new ReleaseStore(root).readCached(release);
            assertEquals(8, payload.size());
            assertArrayEquals(binary, payload.get("kombi-player"));
            assertArrayEquals(binary, payload.get("pf_aa"));
            Files.write(new File(dir, "release.json").toPath(), metadata.toString().getBytes(java.nio.charset.StandardCharsets.UTF_8));
            for (String state : new String[]{"present", "absent", "not-executable"}) {
                java.util.List<String> logs = new java.util.ArrayList<>();
                new HeadUnitInstaller((command, input, timeout, limit) -> {
                    if (command.equals("/bin/sh -s -- status")) return ("Kombi player file: " + state + " (/opt/aa/kombi-player)\n").getBytes(java.nio.charset.StandardCharsets.UTF_8);
                    for (Map.Entry<String, byte[]> file : payload.entrySet()) {
                        String name = file.getKey().substring(file.getKey().lastIndexOf('/') + 1);
                        if (command.contains("/" + name + "';")) return file.getValue();
                    }
                    return new byte[0];
                }, logs::add).status(new byte[0], new ReleaseStore(root));
                assertEquals(state.equals("present"), logs.stream().anyMatch(line -> line.startsWith("Совпадение всех файлов по SHA-256:")));
            }
            Files.write(new File(dir, "kombi-player").toPath(), new byte[]{1});
            try {
                new ReleaseStore(root).readCached(release);
                fail("Corrupt player accepted");
            } catch (IOException expected) { }
        } finally {
            for (File file : dir.listFiles()) file.delete();
            dir.delete(); root.delete();
        }
        entries.put(entries.getJSONObject(0));
        try { new ReleaseStore.Release(metadata); fail("Duplicate player accepted"); }
        catch (IOException expected) { }
        entries.remove(entries.length() - 1);
        entries.remove(0);
        try { new ReleaseStore.Release(metadata); fail("Missing player accepted"); }
        catch (IOException expected) { }
    }

    @Test public void acceptsCompleteOfficialLayoutAndRejectsUnexpectedFiles() throws Exception {
        Map<String, byte[]> files = validArchive();
        assertEquals(5, ReleaseStore.unpackPlugin(zip(files)).size());
        files.put("release/extra.sh", new byte[]{1});
        expectRejection(zip(files));
    }

    @Test public void rejectsTraversalAndSplitPluginDirectories() throws Exception {
        Map<String, byte[]> files = validArchive();
        files.put("../notes.md", new byte[]{1});
        expectRejection(zip(files));
        files.remove("../notes.md");
        files.put("elsewhere/NbtAad.xml", files.remove("release/NbtAad.xml"));
        expectRejection(zip(files));
    }

    @Test public void rejectsInvalidExecutableAndResourceArchive() throws Exception {
        Map<String, byte[]> files = validArchive();
        files.put("release/libNbtAad.so", new byte[]{1});
        expectRejection(zip(files));
        files = validArchive();
        files.put("release/NbtAad_ALL_Images.zip", new byte[]{1});
        expectRejection(zip(files));
    }

    private static Map<String, byte[]> validArchive() throws IOException {
        Map<String, byte[]> files = new LinkedHashMap<>();
        for (String name : ReleaseStore.PLUGIN) files.put("release/" + name, new byte[]{'x'});
        byte[] elf = new byte[52];
        System.arraycopy(new byte[]{0x7f, 'E', 'L', 'F', 1, 1, 1}, 0, elf, 0, 7);
        elf[16] = 3;
        elf[18] = 40;
        elf[40] = 52;
        files.put("release/libNbtAad.so", elf);
        byte[] resources = zip(java.util.Collections.singletonMap("resource", new byte[]{1}));
        files.put("release/NbtAad_ALL_Images.zip", resources);
        files.put("release/NbtAad_ALL_Texts.zip", resources);
        return files;
    }

    private static byte[] zip(Map<String, byte[]> files) throws IOException {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        try (ZipOutputStream zip = new ZipOutputStream(out)) {
            for (Map.Entry<String, byte[]> file : files.entrySet()) {
                zip.putNextEntry(new ZipEntry(file.getKey()));
                zip.write(file.getValue());
                zip.closeEntry();
            }
        }
        return out.toByteArray();
    }

    private static void expectRejection(byte[] data) {
        try {
            ReleaseStore.unpackPlugin(data);
            fail("Expected invalid archive to be rejected");
        } catch (IOException expected) {}
    }
}
