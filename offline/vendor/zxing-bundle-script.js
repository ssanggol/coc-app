const fs=require('fs'),path=require('path');
const root=path.resolve('zxout');const files=[];
(function walk(d){for(const f of fs.readdirSync(d)){const p=path.join(d,f);if(fs.statSync(p).isDirectory())walk(p);else if(f.endsWith('.js'))files.push(p)}})(root);
let out='/* ZXing-js library v0.21.3 (Apache-2.0), bundled offline */\n(function(global){var __m={},__c={};\n';
for(const f of files){const id=path.relative(root,f).replace(/\\/g,'/').replace(/\.js$/,'');out+='__m['+JSON.stringify(id)+']=function(exports,require,module){\n'+fs.readFileSync(f,'utf8').replace(/\/\/# sourceMappingURL.*$/m,'')+'\n};\n';}
out+=`function __res(from,req){var base=from.split('/');base.pop();var parts=req.split('/');parts.forEach(function(p){if(p==='.')return;if(p==='..')base.pop();else base.push(p)});var id=base.join('/');if(__m[id])return id;if(__m[id+'/index'])return id+'/index';throw new Error('ZXing bundle: cannot resolve '+req+' from '+from)}
function __req(id){if(__c[id])return __c[id].exports;var module={exports:{}};__c[id]=module;__m[id](module.exports,function(r){return __req(__res(id,r))},module);return module.exports}
global.ZXing=__req('index');})(typeof window!=='undefined'?window:globalThis);\n`;
fs.writeFileSync('zxing.bundle.js',out);console.log(files.length,out.length);
