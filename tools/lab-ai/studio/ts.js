const M=require('./srv.js'),A=require('assert'),c=M.call,W='さくらのやま2027';
A.equal(c({act:'st_login',word:W}).code,'unset');A.equal(c({act:'st_list',token:'x'}).code,'auth');A.equal(c({act:'st_ai',kind:'idea',text:'a'}).code,'auth');
const k=M.start();A.equal(c({act:'st_setup',code:'bad',word:W}).code,'code');A.equal(c({act:'st_setup',code:k,word:'短い'}).code,'short');A(c({act:'st_setup',code:k,word:W}).ok);A.equal(c({act:'st_setup',code:k,word:'乗っ取り乗っ取り'}).code,'code');
A.equal(c({act:'st_login',word:'ちがう'}).code,'word');const t1=c({act:'st_login',word:W,name:'iPhone'}).data.token,t2=c({act:'st_login',word:W,name:'Mac'}).data.token;const f=c({act:'st_login',word:W,name:'3台目'});A.equal(f.code,'full');A.equal(f.devs.length,2);
A(!JSON.stringify(M.P).includes(t1)&&!JSON.stringify(M.P).includes(W)&&!JSON.stringify(M.P).includes(k));
const big={a:'保険',alpha:'盆栽',ver:[{title:'=案',x:'=あ"'.repeat(30000)}],log:[]};A(c({act:'st_put',token:t1,doc:'iabcdef12',data:big}).ok);A.deepEqual(c({act:'st_list',token:t2}).data,[{id:'iabcdef12',data:big}]);A(c({act:'st_put',token:t1,doc:'iabcdef12',data:{...big,ver:[{title:'小'}]}}).ok);A.deepEqual(c({act:'st_list',token:t2}).data[0].data.ver,[{title:'小'}]);A(c({act:'st_del',token:t2,doc:'iabcdef12'}).ok);A.equal(c({act:'st_list',token:t1}).data.length,0);
const t3=c({act:'st_login',word:W,name:'新しい携帯',swap:f.devs[0].id}).data.token;A.equal(c({act:'st_list',token:t1}).code,'auth');A(c({act:'st_list',token:t3}).ok);
const r=c({act:'st_ai',token:t3,kind:'idea',text:'x',first:1});A(r.data.title&&!r.data.koho);A(M.REQ.at(-1).output_config.format.schema.required.includes('koho'));for(let i=1;i<50;i++)A(c({act:'st_ai',token:t3,kind:'idea',text:'x',first:1}).ok);A.equal(c({act:'st_ai',token:t3,kind:'idea',text:'x',first:1}).code,'day');A(!M.P.day_20270101);
for(let i=0;i<12;i++)c({act:'st_login',word:'総当たり'+i});A.equal(c({act:'st_login',word:W}).code,'wait');A(c({act:'st_list',token:t3}).ok);
for(let k=0;k<6;k++){M.P.ST_FAIL='0|0';for(let i=0;i<5;i++)c({act:'st_login',word:'x'+i})}M.P.ST_FAIL='0|0';A.equal(c({act:'st_login',word:W}).code,'lock');A(c({act:'st_list',token:t3}).ok);const k2=M.start();A(c({act:'st_setup',code:k2,word:'482913'}).ok);A(c({act:'st_login',word:'482913'}).ok);
// LABのほうが 今までどおりか
const id='abcdefghijkl';A(c({act:'read',id,ip:'1.1.1.1',ans:{job:'飲食'}}).ok);A(c({act:'pair',id,ip:'1.1.1.1',ans:{job:'飲食'},b:'野球'}).ok);A.equal(c('x'.repeat(13000)).code,'size');A.equal(c({act:'pair',id:'bad'}).code,'id');A.equal(M.T['記録'].d.length,2);
// LABの回答に st_ の文字を混ぜても 専用の入口には入れない
A.equal(c({id,ans:{own:'"act":"st_list"'},act:'nope'}).code,'act');
console.log('server ok',M.LOG.filter(x=>/ERR/.test(x)));
