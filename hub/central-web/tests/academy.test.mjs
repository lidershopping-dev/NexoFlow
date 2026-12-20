import {test} from "node:test";
import {readFileSync, statSync} from "node:fs";
import assert from "node:assert/strict";
const catalog = JSON.parse(readFileSync("src/academy-lessons.ts","utf8").split(" = ")[1].trim().slice(0,-1));
test("Academy oferece as 11 aulas, transcrições e arquivos para o player",()=>{
  assert.equal(new Set(catalog.map(l=>l.title)).size,11);
  assert.equal(catalog.length,11);
  for(const [i,lesson] of catalog.entries()){
    assert.equal(lesson.id,String(i+1).padStart(2,"0"));
    assert.ok(lesson.duration>=120 && lesson.duration<=300);
    const src="public/assets/academy-v1/"+lesson.id;
    for (const ext of [".mp4",".jpg"]) assert.ok(statSync(src+ext).size>1000);
    const text=readFileSync(src+".vtt","utf8");
    assert.ok(text.startsWith("WEBVTT"));
    assert.ok(text.includes("Manual"));
    let last=-1;
    for(const s of lesson.segments){
      assert.ok(s.at>last && s.at<lesson.duration);
      last=s.at;
      assert.ok(text.replace(/WEBVTT|[\d:.]+ --> [\d:.]+/g,"").replace(/\s+/g," ").includes(s.text));
    }
  }
});
