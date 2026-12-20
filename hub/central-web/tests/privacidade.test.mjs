import { test } from "node:test";
import assert from "node:assert/strict";
import { readFile, readdir } from "node:fs/promises";

test("atalhos do Hub não distribuem destinos privados do Cloudflare", async () => {
  for (const base of ["src", "tests"]) {
    for (const name of await readdir(base, { recursive: true })) {
      if (!/\.(?:tsx?|m?js)$/.test(name)) continue;
      const source = await readFile(base + "/" + name, "utf8");
      for (const [url] of source.matchAll(/https:\/\/(?:one\.)?dash\.cloudflare\.com[^"'\s`<>]*/gi)) {
        assert.ok(["https://one.dash.cloudflare.com/", "https://dash.cloudflare.com/profile"].includes(url),
          "Atalho administrativo fora da lista pública permitida");
      }
    }
  }
});
