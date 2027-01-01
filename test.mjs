import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import {runInNewContext} from 'node:vm';
const source = readFileSync(new URL('./docs/index.html',import.meta.url), 'utf8');
const compare = runInNewContext(source.split('<script>')[1].split('const byId')[0]+';compare');
assert.equal(compare(300,90,40,85).net,55);
assert.equal(compare(120,60,30,30).net,0);
assert.equal(compare(30,60,40,85).net,-105);
assert.equal(compare(90,90,20,0).minutes,0);
assert.equal(compare(0,0,0,0).net,0);
assert.equal(compare(15,0,10.5,2.25).net,0.38);
for(const invalid of [-1,NaN,null,undefined,Infinity,'']) {
  for (let i=0;i<4;i++) {
    const inputs=[60,5,50,45];
    inputs[i]=invalid;
    assert.equal(compare(...inputs),null);
  }
}
console.log('Calculator checks passed.');

assert.equal(compare(0,15,10.5,0).net,-2.63);
