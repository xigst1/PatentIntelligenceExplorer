var mr={value:()=>{}};function it(){for(var t=0,n=arguments.length,e={},r;t<n;++t){if(!(r=arguments[t]+"")||r in e||/[\s.]/.
test(r))throw new Error("illegal type: "+r);e[r]=[]}return new Ft(e)}function Ft(t){this._=t}function yr(t,n){return t.trim().
split(/^|\s+/).map(function(e){var r="",i=e.indexOf(".");if(i>=0&&(r=e.slice(i+1),e=e.slice(0,i)),e&&!n.hasOwnProperty(e))
throw new Error("unknown type: "+e);return{type:e,name:r}})}Ft.prototype=it.prototype={constructor:Ft,on:function(t,n){var e=this.
_,r=yr(t+"",e),i,o=-1,a=r.length;if(arguments.length<2){for(;++o<a;)if((i=(t=r[o]).type)&&(i=dr(e[i],t.name)))return i;return}
if(n!=null&&typeof n!="function")throw new Error("invalid callback: "+n);for(;++o<a;)if(i=(t=r[o]).type)e[i]=Qn(e[i],t.name,
n);else if(n==null)for(i in e)e[i]=Qn(e[i],t.name,null);return this},copy:function(){var t={},n=this._;for(var e in n)t[e]=
n[e].slice();return new Ft(t)},call:function(t,n){if((i=arguments.length-2)>0)for(var e=new Array(i),r=0,i,o;r<i;++r)e[r]=
arguments[r+2];if(!this._.hasOwnProperty(t))throw new Error("unknown type: "+t);for(o=this._[t],r=0,i=o.length;r<i;++r)o[r].
value.apply(n,e)},apply:function(t,n,e){if(!this._.hasOwnProperty(t))throw new Error("unknown type: "+t);for(var r=this.
_[t],i=0,o=r.length;i<o;++i)r[i].value.apply(n,e)}};function dr(t,n){for(var e=0,r=t.length,i;e<r;++e)if((i=t[e]).name===
n)return i.value}function Qn(t,n,e){for(var r=0,i=t.length;r<i;++r)if(t[r].name===n){t[r]=mr,t=t.slice(0,r).concat(t.slice(
r+1));break}return e!=null&&t.push({name:n,value:e}),t}var pn="http://www.w3.org/1999/xhtml",Zn={svg:"http://www.w3.org/2000/svg",xhtml:pn,xlink:"http://www.w3.org/1999/xlink",
xml:"http://www.w3.org/XML/1998/namespace",xmlns:"http://www.w3.org/2000/xmlns/"};function zt(t){var n=t+="",e=n.indexOf(
":");return e>=0&&(n=t.slice(0,e))!=="xmlns"&&(t=t.slice(e+1)),Zn.hasOwnProperty(n)?{space:Zn[n],local:t}:t}function vr(t){
return function(){var n=this.ownerDocument,e=this.namespaceURI;return e===pn&&n.documentElement.namespaceURI===pn?n.createElement(
t):n.createElementNS(e,t)}}function xr(t){return function(){return this.ownerDocument.createElementNS(t.space,t.local)}}
function Wn(t){var n=zt(t);return(n.local?xr:vr)(n)}function wr(){}function Yt(t){return t==null?wr:function(){return this.
querySelector(t)}}function _r(t){typeof t!="function"&&(t=Yt(t));for(var n=this._groups,e=n.length,r=new Array(e),i=0;i<
e;++i)for(var o=n[i],a=o.length,u=r[i]=new Array(a),s,c,l=0;l<a;++l)(s=o[l])&&(c=t.call(s,s.__data__,l,o))&&("__data__"in
s&&(c.__data__=s.__data__),u[l]=c);return new V(r,this._parents)}function br(t){return t==null?[]:Array.isArray(t)?t:Array.
from(t)}function Mr(){return[]}function mn(t){return t==null?Mr:function(){return this.querySelectorAll(t)}}function Nr(t){
return function(){return br(t.apply(this,arguments))}}function Ar(t){typeof t=="function"?t=Nr(t):t=mn(t);for(var n=this.
_groups,e=n.length,r=[],i=[],o=0;o<e;++o)for(var a=n[o],u=a.length,s,c=0;c<u;++c)(s=a[c])&&(r.push(t.call(s,s.__data__,c,
a)),i.push(s));return new V(r,i)}function yn(t){return function(){return this.matches(t)}}function Jn(t){return function(n){
return n.matches(t)}}var kr=Array.prototype.find;function Er(t){return function(){return kr.call(this.children,t)}}function zr(){
return this.firstElementChild}function Ir(t){return this.select(t==null?zr:Er(typeof t=="function"?t:Jn(t)))}var Sr=Array.
prototype.filter;function Tr(){return Array.from(this.children)}function Cr(t){return function(){return Sr.call(this.children,
t)}}function Or(t){return this.selectAll(t==null?Tr:Cr(typeof t=="function"?t:Jn(t)))}function $r(t){typeof t!="function"&&
(t=yn(t));for(var n=this._groups,e=n.length,r=new Array(e),i=0;i<e;++i)for(var o=n[i],a=o.length,u=r[i]=[],s,c=0;c<a;++c)
(s=o[c])&&t.call(s,s.__data__,c,o)&&u.push(s);return new V(r,this._parents)}function jn(t){return new Array(t.length)}function Dr(){
return new V(this._enter||this._groups.map(jn),this._parents)}function Ht(t,n){this.ownerDocument=t.ownerDocument,this.namespaceURI=
t.namespaceURI,this._next=null,this._parent=t,this.__data__=n}Ht.prototype={constructor:Ht,appendChild:function(t){return this.
_parent.insertBefore(t,this._next)},insertBefore:function(t,n){return this._parent.insertBefore(t,n)},querySelector:function(t){
return this._parent.querySelector(t)},querySelectorAll:function(t){return this._parent.querySelectorAll(t)}};function Rr(t){
return function(){return t}}function Pr(t,n,e,r,i,o){for(var a=0,u,s=n.length,c=o.length;a<c;++a)(u=n[a])?(u.__data__=o[a],
r[a]=u):e[a]=new Ht(t,o[a]);for(;a<s;++a)(u=n[a])&&(i[a]=u)}function Br(t,n,e,r,i,o,a){var u,s,c=new Map,l=n.length,y=o.
length,h=new Array(l),p;for(u=0;u<l;++u)(s=n[u])&&(h[u]=p=a.call(s,s.__data__,u,n)+"",c.has(p)?i[u]=s:c.set(p,s));for(u=
0;u<y;++u)p=a.call(t,o[u],u,o)+"",(s=c.get(p))?(r[u]=s,s.__data__=o[u],c.delete(p)):e[u]=new Ht(t,o[u]);for(u=0;u<l;++u)
(s=n[u])&&c.get(h[u])===s&&(i[u]=s)}function Xr(t){return t.__data__}function qr(t,n){if(!arguments.length)return Array.
from(this,Xr);var e=n?Br:Pr,r=this._parents,i=this._groups;typeof t!="function"&&(t=Rr(t));for(var o=i.length,a=new Array(
o),u=new Array(o),s=new Array(o),c=0;c<o;++c){var l=r[c],y=i[c],h=y.length,p=Fr(t.call(l,l&&l.__data__,c,r)),b=p.length,
v=u[c]=new Array(b),d=a[c]=new Array(b),m=s[c]=new Array(h);e(l,y,v,d,m,p,n);for(var _=0,k=0,g,M;_<b;++_)if(g=v[_]){for(_>=
k&&(k=_+1);!(M=d[k])&&++k<b;);g._next=M||null}}return a=new V(a,r),a._enter=u,a._exit=s,a}function Fr(t){return typeof t==
"object"&&"length"in t?t:Array.from(t)}function Hr(){return new V(this._exit||this._groups.map(jn),this._parents)}function Yr(t,n,e){
var r=this.enter(),i=this,o=this.exit();return typeof t=="function"?(r=t(r),r&&(r=r.selection())):r=r.append(t+""),n!=null&&
(i=n(i),i&&(i=i.selection())),e==null?o.remove():e(o),r&&i?r.merge(i).order():i}function Lr(t){for(var n=t.selection?t.selection():
t,e=this._groups,r=n._groups,i=e.length,o=r.length,a=Math.min(i,o),u=new Array(i),s=0;s<a;++s)for(var c=e[s],l=r[s],y=c.
length,h=u[s]=new Array(y),p,b=0;b<y;++b)(p=c[b]||l[b])&&(h[b]=p);for(;s<i;++s)u[s]=e[s];return new V(u,this._parents)}function Vr(){
for(var t=this._groups,n=-1,e=t.length;++n<e;)for(var r=t[n],i=r.length-1,o=r[i],a;--i>=0;)(a=r[i])&&(o&&a.compareDocumentPosition(
o)^4&&o.parentNode.insertBefore(a,o),o=a);return this}function Kr(t){t||(t=Gr);function n(y,h){return y&&h?t(y.__data__,
h.__data__):!y-!h}for(var e=this._groups,r=e.length,i=new Array(r),o=0;o<r;++o){for(var a=e[o],u=a.length,s=i[o]=new Array(
u),c,l=0;l<u;++l)(c=a[l])&&(s[l]=c);s.sort(n)}return new V(i,this._parents).order()}function Gr(t,n){return t<n?-1:t>n?1:
t>=n?0:NaN}function Ur(){var t=arguments[0];return arguments[0]=this,t.apply(null,arguments),this}function Qr(){return Array.
from(this)}function Zr(){for(var t=this._groups,n=0,e=t.length;n<e;++n)for(var r=t[n],i=0,o=r.length;i<o;++i){var a=r[i];
if(a)return a}return null}function Wr(){let t=0;for(let n of this)++t;return t}function Jr(){return!this.node()}function jr(t){
for(var n=this._groups,e=0,r=n.length;e<r;++e)for(var i=n[e],o=0,a=i.length,u;o<a;++o)(u=i[o])&&t.call(u,u.__data__,o,i);
return this}function ti(t){return function(){this.removeAttribute(t)}}function ni(t){return function(){this.removeAttributeNS(
t.space,t.local)}}function ei(t,n){return function(){this.setAttribute(t,n)}}function ri(t,n){return function(){this.setAttributeNS(
t.space,t.local,n)}}function ii(t,n){return function(){var e=n.apply(this,arguments);e==null?this.removeAttribute(t):this.
setAttribute(t,e)}}function oi(t,n){return function(){var e=n.apply(this,arguments);e==null?this.removeAttributeNS(t.space,
t.local):this.setAttributeNS(t.space,t.local,e)}}function ai(t,n){var e=zt(t);if(arguments.length<2){var r=this.node();return e.
local?r.getAttributeNS(e.space,e.local):r.getAttribute(e)}return this.each((n==null?e.local?ni:ti:typeof n=="function"?e.
local?oi:ii:e.local?ri:ei)(e,n))}function te(t){return t.ownerDocument&&t.ownerDocument.defaultView||t.document&&t||t.defaultView}
function ui(t){return function(){this.style.removeProperty(t)}}function si(t,n,e){return function(){this.style.setProperty(
t,n,e)}}function ci(t,n,e){return function(){var r=n.apply(this,arguments);r==null?this.style.removeProperty(t):this.style.
setProperty(t,r,e)}}function li(t,n,e){return arguments.length>1?this.each((n==null?ui:typeof n=="function"?ci:si)(t,n,e??
"")):ht(this.node(),t)}function ht(t,n){return t.style.getPropertyValue(n)||te(t).getComputedStyle(t,null).getPropertyValue(
n)}function fi(t){return function(){delete this[t]}}function hi(t,n){return function(){this[t]=n}}function pi(t,n){return function(){
var e=n.apply(this,arguments);e==null?delete this[t]:this[t]=e}}function gi(t,n){return arguments.length>1?this.each((n==
null?fi:typeof n=="function"?pi:hi)(t,n)):this.node()[t]}function ne(t){return t.trim().split(/^|\s+/)}function dn(t){return t.
classList||new ee(t)}function ee(t){this._node=t,this._names=ne(t.getAttribute("class")||"")}ee.prototype={add:function(t){
var n=this._names.indexOf(t);n<0&&(this._names.push(t),this._node.setAttribute("class",this._names.join(" ")))},remove:function(t){
var n=this._names.indexOf(t);n>=0&&(this._names.splice(n,1),this._node.setAttribute("class",this._names.join(" ")))},contains:function(t){
return this._names.indexOf(t)>=0}};function re(t,n){for(var e=dn(t),r=-1,i=n.length;++r<i;)e.add(n[r])}function ie(t,n){
for(var e=dn(t),r=-1,i=n.length;++r<i;)e.remove(n[r])}function mi(t){return function(){re(this,t)}}function yi(t){return function(){
ie(this,t)}}function di(t,n){return function(){(n.apply(this,arguments)?re:ie)(this,t)}}function vi(t,n){var e=ne(t+"");
if(arguments.length<2){for(var r=dn(this.node()),i=-1,o=e.length;++i<o;)if(!r.contains(e[i]))return!1;return!0}return this.
each((typeof n=="function"?di:n?mi:yi)(e,n))}function xi(){this.textContent=""}function wi(t){return function(){this.textContent=
t}}function _i(t){return function(){var n=t.apply(this,arguments);this.textContent=n??""}}function bi(t){return arguments.
length?this.each(t==null?xi:(typeof t=="function"?_i:wi)(t)):this.node().textContent}function Mi(){this.innerHTML=""}function Ni(t){
return function(){this.innerHTML=t}}function Ai(t){return function(){var n=t.apply(this,arguments);this.innerHTML=n??""}}
function ki(t){return arguments.length?this.each(t==null?Mi:(typeof t=="function"?Ai:Ni)(t)):this.node().innerHTML}function Ei(){
this.nextSibling&&this.parentNode.appendChild(this)}function zi(){return this.each(Ei)}function Ii(){this.previousSibling&&
this.parentNode.insertBefore(this,this.parentNode.firstChild)}function Si(){return this.each(Ii)}function Ti(t){var n=typeof t==
"function"?t:Wn(t);return this.select(function(){return this.appendChild(n.apply(this,arguments))})}function Ci(){return null}
function Oi(t,n){var e=typeof t=="function"?t:Wn(t),r=n==null?Ci:typeof n=="function"?n:Yt(n);return this.select(function(){
return this.insertBefore(e.apply(this,arguments),r.apply(this,arguments)||null)})}function $i(){var t=this.parentNode;t&&
t.removeChild(this)}function Di(){return this.each($i)}function Ri(){var t=this.cloneNode(!1),n=this.parentNode;return n?
n.insertBefore(t,this.nextSibling):t}function Pi(){var t=this.cloneNode(!0),n=this.parentNode;return n?n.insertBefore(t,
this.nextSibling):t}function Bi(t){return this.select(t?Pi:Ri)}function Xi(t){return arguments.length?this.property("__d\
ata__",t):this.node().__data__}function qi(t){return function(n){t.call(this,n,this.__data__)}}function Fi(t){return t.trim().
split(/^|\s+/).map(function(n){var e="",r=n.indexOf(".");return r>=0&&(e=n.slice(r+1),n=n.slice(0,r)),{type:n,name:e}})}
function Hi(t){return function(){var n=this.__on;if(n){for(var e=0,r=-1,i=n.length,o;e<i;++e)o=n[e],(!t.type||o.type===t.
type)&&o.name===t.name?this.removeEventListener(o.type,o.listener,o.options):n[++r]=o;++r?n.length=r:delete this.__on}}}
function Yi(t,n,e){return function(){var r=this.__on,i,o=qi(n);if(r){for(var a=0,u=r.length;a<u;++a)if((i=r[a]).type===t.
type&&i.name===t.name){this.removeEventListener(i.type,i.listener,i.options),this.addEventListener(i.type,i.listener=o,i.
options=e),i.value=n;return}}this.addEventListener(t.type,o,e),i={type:t.type,name:t.name,value:n,listener:o,options:e},
r?r.push(i):this.__on=[i]}}function Li(t,n,e){var r=Fi(t+""),i,o=r.length,a;if(arguments.length<2){var u=this.node().__on;
if(u){for(var s=0,c=u.length,l;s<c;++s)for(i=0,l=u[s];i<o;++i)if((a=r[i]).type===l.type&&a.name===l.name)return l.value}
return}for(u=n?Yi:Hi,i=0;i<o;++i)this.each(u(r[i],n,e));return this}function oe(t,n,e){var r=te(t),i=r.CustomEvent;typeof i==
"function"?i=new i(n,e):(i=r.document.createEvent("Event"),e?(i.initEvent(n,e.bubbles,e.cancelable),i.detail=e.detail):i.
initEvent(n,!1,!1)),t.dispatchEvent(i)}function Vi(t,n){return function(){return oe(this,t,n)}}function Ki(t,n){return function(){
return oe(this,t,n.apply(this,arguments))}}function Gi(t,n){return this.each((typeof n=="function"?Ki:Vi)(t,n))}function*Ui(){
for(var t=this._groups,n=0,e=t.length;n<e;++n)for(var r=t[n],i=0,o=r.length,a;i<o;++i)(a=r[i])&&(yield a)}var ae=[null];
function V(t,n){this._groups=t,this._parents=n}function pt(){return new V([[document.documentElement]],ae)}function Qi(){
return this}V.prototype=pt.prototype={constructor:V,select:_r,selectAll:Ar,selectChild:Ir,selectChildren:Or,filter:$r,data:qr,
enter:Dr,exit:Hr,join:Yr,merge:Lr,selection:Qi,order:Vr,sort:Kr,call:Ur,nodes:Qr,node:Zr,size:Wr,empty:Jr,each:jr,attr:ai,
style:li,property:gi,classed:vi,text:bi,html:ki,raise:zi,lower:Si,append:Ti,insert:Oi,remove:Di,clone:Bi,datum:Xi,on:Li,
dispatch:Gi,[Symbol.iterator]:Ui};function K(t){return typeof t=="string"?new V([[document.querySelector(t)]],[document.
documentElement]):new V([[t]],ae)}var Zi=0;function Wi(){return new gn}function gn(){this._="@"+(++Zi).toString(36)}gn.prototype=Wi.prototype={constructor:gn,
get:function(t){for(var n=this._;!(n in t);)if(!(t=t.parentNode))return;return t[n]},set:function(t,n){return t[this._]=
n},remove:function(t){return this._ in t&&delete t[this._]},toString:function(){return this._}};function Ji(t){let n;for(;n=
t.sourceEvent;)t=n;return t}function Q(t,n){if(t=Ji(t),n===void 0&&(n=t.currentTarget),n){var e=n.ownerSVGElement||n;if(e.
createSVGPoint){var r=e.createSVGPoint();return r.x=t.clientX,r.y=t.clientY,r=r.matrixTransform(n.getScreenCTM().inverse()),
[r.x,r.y]}if(n.getBoundingClientRect){var i=n.getBoundingClientRect();return[t.clientX-i.left-n.clientLeft,t.clientY-i.top-
n.clientTop]}}return[t.pageX,t.pageY]}var ji={passive:!1},It={capture:!0,passive:!1};function vn(t){t.stopImmediatePropagation()}function wt(t){t.preventDefault(),
t.stopImmediatePropagation()}function wn(t){var n=t.document.documentElement,e=K(t).on("dragstart.drag",wt,It);"onselect\
start"in n?e.on("selectstart.drag",wt,It):(n.__noselect=n.style.MozUserSelect,n.style.MozUserSelect="none")}function _n(t,n){
var e=t.document.documentElement,r=K(t).on("dragstart.drag",null);n&&(r.on("click.drag",wt,It),setTimeout(function(){r.on(
"click.drag",null)},0)),"onselectstart"in e?r.on("selectstart.drag",null):(e.style.MozUserSelect=e.__noselect,delete e.__noselect)}
var Lt=t=>()=>t;function xn(t,{sourceEvent:n,subject:e,target:r,identifier:i,active:o,x:a,y:u,dx:s,dy:c,dispatch:l}){Object.
defineProperties(this,{type:{value:t,enumerable:!0,configurable:!0},sourceEvent:{value:n,enumerable:!0,configurable:!0},
subject:{value:e,enumerable:!0,configurable:!0},target:{value:r,enumerable:!0,configurable:!0},identifier:{value:i,enumerable:!0,
configurable:!0},active:{value:o,enumerable:!0,configurable:!0},x:{value:a,enumerable:!0,configurable:!0},y:{value:u,enumerable:!0,
configurable:!0},dx:{value:s,enumerable:!0,configurable:!0},dy:{value:c,enumerable:!0,configurable:!0},_:{value:l}})}xn.
prototype.on=function(){var t=this._.on.apply(this._,arguments);return t===this._?this:t};function to(t){return!t.ctrlKey&&
!t.button}function no(){return this.parentNode}function eo(t,n){return n??{x:t.x,y:t.y}}function ro(){return navigator.maxTouchPoints||
"ontouchstart"in this}function ue(){var t=to,n=no,e=eo,r=ro,i={},o=it("start","drag","end"),a=0,u,s,c,l,y=0;function h(g){
g.on("mousedown.drag",p).filter(r).on("touchstart.drag",d).on("touchmove.drag",m,ji).on("touchend.drag touchcancel.drag",
_).style("touch-action","none").style("-webkit-tap-highlight-color","rgba(0,0,0,0)")}function p(g,M){if(!(l||!t.call(this,
g,M))){var E=k(this,n.call(this,g,M),g,M,"mouse");E&&(K(g.view).on("mousemove.drag",b,It).on("mouseup.drag",v,It),wn(g.view),
vn(g),c=!1,u=g.clientX,s=g.clientY,E("start",g))}}function b(g){if(wt(g),!c){var M=g.clientX-u,E=g.clientY-s;c=M*M+E*E>y}
i.mouse("drag",g)}function v(g){K(g.view).on("mousemove.drag mouseup.drag",null),_n(g.view,c),wt(g),i.mouse("end",g)}function d(g,M){
if(t.call(this,g,M)){var E=g.changedTouches,z=n.call(this,g,M),T=E.length,D,$;for(D=0;D<T;++D)($=k(this,z,g,M,E[D].identifier,
E[D]))&&(vn(g),$("start",g,E[D]))}}function m(g){var M=g.changedTouches,E=M.length,z,T;for(z=0;z<E;++z)(T=i[M[z].identifier])&&
(wt(g),T("drag",g,M[z]))}function _(g){var M=g.changedTouches,E=M.length,z,T;for(l&&clearTimeout(l),l=setTimeout(function(){
l=null},500),z=0;z<E;++z)(T=i[M[z].identifier])&&(vn(g),T("end",g,M[z]))}function k(g,M,E,z,T,D){var $=o.copy(),P=Q(D||E,
M),x,I,f;if((f=e.call(g,new xn("beforestart",{sourceEvent:E,target:h,identifier:T,active:a,x:P[0],y:P[1],dx:0,dy:0,dispatch:$}),
z))!=null)return x=f.x-P[0]||0,I=f.y-P[1]||0,function N(w,A,S){var C=P,O;switch(w){case"start":i[T]=N,O=a++;break;case"e\
nd":delete i[T],--a;case"drag":P=Q(S||A,M),O=a;break}$.call(w,g,new xn(w,{sourceEvent:A,subject:f,target:h,identifier:T,
active:O,x:P[0]+x,y:P[1]+I,dx:P[0]-C[0],dy:P[1]-C[1],dispatch:$}),z)}}return h.filter=function(g){return arguments.length?
(t=typeof g=="function"?g:Lt(!!g),h):t},h.container=function(g){return arguments.length?(n=typeof g=="function"?g:Lt(g),
h):n},h.subject=function(g){return arguments.length?(e=typeof g=="function"?g:Lt(g),h):e},h.touchable=function(g){return arguments.
length?(r=typeof g=="function"?g:Lt(!!g),h):r},h.on=function(){var g=o.on.apply(o,arguments);return g===o?h:g},h.clickDistance=
function(g){return arguments.length?(y=(g=+g)*g,h):Math.sqrt(y)},h}function Nt(t,n,e){t.prototype=n.prototype=e,e.constructor=t}function Ct(t,n){var e=Object.create(t.prototype);for(var r in n)
e[r]=n[r];return e}function lt(){}var dt=.7,Mt=1/dt,_t="\\s*([+-]?\\d+)\\s*",St="\\s*([+-]?(?:\\d*\\.)?\\d+(?:[eE][+-]?\\d+)?\
)\\s*",j="\\s*([+-]?(?:\\d*\\.)?\\d+(?:[eE][+-]?\\d+)?)%\\s*",io=/^#([0-9a-f]{3,8})$/,oo=new RegExp(`^rgb\\(${_t},${_t},${_t}\
\\)$`),ao=new RegExp(`^rgb\\(${j},${j},${j}\\)$`),uo=new RegExp(`^rgba\\(${_t},${_t},${_t},${St}\\)$`),so=new RegExp(`^r\
gba\\(${j},${j},${j},${St}\\)$`),co=new RegExp(`^hsl\\(${St},${j},${j}\\)$`),lo=new RegExp(`^hsla\\(${St},${j},${j},${St}\
\\)$`),se={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,
black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,
chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,
darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,
darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,
darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,
dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,
gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,
indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,
lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,
lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,
lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,
linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,
mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,
midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,
olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,
paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,
powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,
salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,
slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,
tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074};
Nt(lt,vt,{copy(t){return Object.assign(new this.constructor,this,t)},displayable(){return this.rgb().displayable()},hex:ce,
formatHex:ce,formatHex8:fo,formatHsl:ho,formatRgb:le,toString:le});function ce(){return this.rgb().formatHex()}function fo(){
return this.rgb().formatHex8()}function ho(){return xe(this).formatHsl()}function le(){return this.rgb().formatRgb()}function vt(t){
var n,e;return t=(t+"").trim().toLowerCase(),(n=io.exec(t))?(e=n[1].length,n=parseInt(n[1],16),e===6?fe(n):e===3?new X(n>>
8&15|n>>4&240,n>>4&15|n&240,(n&15)<<4|n&15,1):e===8?Vt(n>>24&255,n>>16&255,n>>8&255,(n&255)/255):e===4?Vt(n>>12&15|n>>8&
240,n>>8&15|n>>4&240,n>>4&15|n&240,((n&15)<<4|n&15)/255):null):(n=oo.exec(t))?new X(n[1],n[2],n[3],1):(n=ao.exec(t))?new X(
n[1]*255/100,n[2]*255/100,n[3]*255/100,1):(n=uo.exec(t))?Vt(n[1],n[2],n[3],n[4]):(n=so.exec(t))?Vt(n[1]*255/100,n[2]*255/
100,n[3]*255/100,n[4]):(n=co.exec(t))?ge(n[1],n[2]/100,n[3]/100,1):(n=lo.exec(t))?ge(n[1],n[2]/100,n[3]/100,n[4]):se.hasOwnProperty(
t)?fe(se[t]):t==="transparent"?new X(NaN,NaN,NaN,0):null}function fe(t){return new X(t>>16&255,t>>8&255,t&255,1)}function Vt(t,n,e,r){
return r<=0&&(t=n=e=NaN),new X(t,n,e,r)}function En(t){return t instanceof lt||(t=vt(t)),t?(t=t.rgb(),new X(t.r,t.g,t.b,
t.opacity)):new X}function Ot(t,n,e,r){return arguments.length===1?En(t):new X(t,n,e,r??1)}function X(t,n,e,r){this.r=+t,
this.g=+n,this.b=+e,this.opacity=+r}Nt(X,Ot,Ct(lt,{brighter(t){return t=t==null?Mt:Math.pow(Mt,t),new X(this.r*t,this.g*
t,this.b*t,this.opacity)},darker(t){return t=t==null?dt:Math.pow(dt,t),new X(this.r*t,this.g*t,this.b*t,this.opacity)},rgb(){
return this},clamp(){return new X(mt(this.r),mt(this.g),mt(this.b),Gt(this.opacity))},displayable(){return-.5<=this.r&&this.
r<255.5&&-.5<=this.g&&this.g<255.5&&-.5<=this.b&&this.b<255.5&&0<=this.opacity&&this.opacity<=1},hex:he,formatHex:he,formatHex8:po,
formatRgb:pe,toString:pe}));function he(){return`#${gt(this.r)}${gt(this.g)}${gt(this.b)}`}function po(){return`#${gt(this.
r)}${gt(this.g)}${gt(this.b)}${gt((isNaN(this.opacity)?1:this.opacity)*255)}`}function pe(){let t=Gt(this.opacity);return`${t===
1?"rgb(":"rgba("}${mt(this.r)}, ${mt(this.g)}, ${mt(this.b)}${t===1?")":`, ${t})`}`}function Gt(t){return isNaN(t)?1:Math.
max(0,Math.min(1,t))}function mt(t){return Math.max(0,Math.min(255,Math.round(t)||0))}function gt(t){return t=mt(t),(t<16?
"0":"")+t.toString(16)}function ge(t,n,e,r){return r<=0?t=n=e=NaN:e<=0||e>=1?t=n=NaN:n<=0&&(t=NaN),new Z(t,n,e,r)}function xe(t){
if(t instanceof Z)return new Z(t.h,t.s,t.l,t.opacity);if(t instanceof lt||(t=vt(t)),!t)return new Z;if(t instanceof Z)return t;
t=t.rgb();var n=t.r/255,e=t.g/255,r=t.b/255,i=Math.min(n,e,r),o=Math.max(n,e,r),a=NaN,u=o-i,s=(o+i)/2;return u?(n===o?a=
(e-r)/u+(e<r)*6:e===o?a=(r-n)/u+2:a=(n-e)/u+4,u/=s<.5?o+i:2-o-i,a*=60):u=s>0&&s<1?0:a,new Z(a,u,s,t.opacity)}function Qt(t,n,e,r){
return arguments.length===1?xe(t):new Z(t,n,e,r??1)}function Z(t,n,e,r){this.h=+t,this.s=+n,this.l=+e,this.opacity=+r}Nt(
Z,Qt,Ct(lt,{brighter(t){return t=t==null?Mt:Math.pow(Mt,t),new Z(this.h,this.s,this.l*t,this.opacity)},darker(t){return t=
t==null?dt:Math.pow(dt,t),new Z(this.h,this.s,this.l*t,this.opacity)},rgb(){var t=this.h%360+(this.h<0)*360,n=isNaN(t)||
isNaN(this.s)?0:this.s,e=this.l,r=e+(e<.5?e:1-e)*n,i=2*e-r;return new X(bn(t>=240?t-240:t+120,i,r),bn(t,i,r),bn(t<120?t+
240:t-120,i,r),this.opacity)},clamp(){return new Z(me(this.h),Kt(this.s),Kt(this.l),Gt(this.opacity))},displayable(){return(0<=
this.s&&this.s<=1||isNaN(this.s))&&0<=this.l&&this.l<=1&&0<=this.opacity&&this.opacity<=1},formatHsl(){let t=Gt(this.opacity);
return`${t===1?"hsl(":"hsla("}${me(this.h)}, ${Kt(this.s)*100}%, ${Kt(this.l)*100}%${t===1?")":`, ${t})`}`}}));function me(t){
return t=(t||0)%360,t<0?t+360:t}function Kt(t){return Math.max(0,Math.min(1,t||0))}function bn(t,n,e){return(t<60?n+(e-n)*
t/60:t<180?e:t<240?n+(e-n)*(240-t)/60:n)*255}var we=Math.PI/180,_e=180/Math.PI,Ut=18,be=.96422,Me=1,Ne=.82521,Ae=4/29,bt=6/
29,ke=3*bt*bt,go=bt*bt*bt;function Ee(t){if(t instanceof tt)return new tt(t.l,t.a,t.b,t.opacity);if(t instanceof ot)return Ie(
t);t instanceof X||(t=En(t));var n=kn(t.r),e=kn(t.g),r=kn(t.b),i=Mn((.2225045*n+.7168786*e+.0606169*r)/Me),o,a;return n===
e&&e===r?o=a=i:(o=Mn((.4360747*n+.3850649*e+.1430804*r)/be),a=Mn((.0139322*n+.0971045*e+.7141733*r)/Ne)),new tt(116*i-16,
500*(o-i),200*(i-a),t.opacity)}function ze(t,n,e,r){return arguments.length===1?Ee(t):new tt(t,n,e,r??1)}function tt(t,n,e,r){this.l=+t,this.a=+n,this.
b=+e,this.opacity=+r}Nt(tt,ze,Ct(lt,{brighter(t){return new tt(this.l+Ut*(t??1),this.a,this.b,this.opacity)},darker(t){return new tt(
this.l-Ut*(t??1),this.a,this.b,this.opacity)},rgb(){var t=(this.l+16)/116,n=isNaN(this.a)?t:t+this.a/500,e=isNaN(this.b)?
t:t-this.b/200;return n=be*Nn(n),t=Me*Nn(t),e=Ne*Nn(e),new X(An(3.1338561*n-1.6168667*t-.4906146*e),An(-.9787684*n+1.9161415*
t+.033454*e),An(.0719453*n-.2289914*t+1.4052427*e),this.opacity)}}));function Mn(t){return t>go?Math.pow(t,1/3):t/ke+Ae}
function Nn(t){return t>bt?t*t*t:ke*(t-Ae)}function An(t){return 255*(t<=.0031308?12.92*t:1.055*Math.pow(t,1/2.4)-.055)}
function kn(t){return(t/=255)<=.04045?t/12.92:Math.pow((t+.055)/1.055,2.4)}function mo(t){if(t instanceof ot)return new ot(
t.h,t.c,t.l,t.opacity);if(t instanceof tt||(t=Ee(t)),t.a===0&&t.b===0)return new ot(NaN,0<t.l&&t.l<100?0:NaN,t.l,t.opacity);
var n=Math.atan2(t.b,t.a)*_e;return new ot(n<0?n+360:n,Math.sqrt(t.a*t.a+t.b*t.b),t.l,t.opacity)}function Zt(t,n,e,r){return arguments.length===1?mo(t):new ot(t,n,e,r??1)}function ot(t,n,e,r){this.h=+t,this.c=+n,this.
l=+e,this.opacity=+r}function Ie(t){if(isNaN(t.h))return new tt(t.l,0,0,t.opacity);var n=t.h*we;return new tt(t.l,Math.cos(
n)*t.c,Math.sin(n)*t.c,t.opacity)}Nt(ot,Zt,Ct(lt,{brighter(t){return new ot(this.h,this.c,this.l+Ut*(t??1),this.opacity)},
darker(t){return new ot(this.h,this.c,this.l-Ut*(t??1),this.opacity)},rgb(){return Ie(this).rgb()}}));var Se=-.14861,zn=1.78277,
In=-.29227,Wt=-.90649,Tt=1.97294,ye=Tt*Wt,de=Tt*zn,ve=zn*In-Wt*Se;function yo(t){if(t instanceof yt)return new yt(t.h,t.
s,t.l,t.opacity);t instanceof X||(t=En(t));var n=t.r/255,e=t.g/255,r=t.b/255,i=(ve*r+ye*n-de*e)/(ve+ye-de),o=r-i,a=(Tt*(e-
i)-In*o)/Wt,u=Math.sqrt(a*a+o*o)/(Tt*i*(1-i)),s=u?Math.atan2(a,o)*_e-120:NaN;return new yt(s<0?s+360:s,u,i,t.opacity)}function Jt(t,n,e,r){
return arguments.length===1?yo(t):new yt(t,n,e,r??1)}function yt(t,n,e,r){this.h=+t,this.s=+n,this.l=+e,this.opacity=+r}
Nt(yt,Jt,Ct(lt,{brighter(t){return t=t==null?Mt:Math.pow(Mt,t),new yt(this.h,this.s,this.l*t,this.opacity)},darker(t){return t=
t==null?dt:Math.pow(dt,t),new yt(this.h,this.s,this.l*t,this.opacity)},rgb(){var t=isNaN(this.h)?0:(this.h+120)*we,n=+this.
l,e=isNaN(this.s)?0:this.s*n*(1-n),r=Math.cos(t),i=Math.sin(t);return new X(255*(n+e*(Se*r+zn*i)),255*(n+e*(In*r+Wt*i)),
255*(n+e*(Tt*r)),this.opacity)}}));function Oe(t,n,e,r,i){var o=t*t,a=o*t;return((1-3*t+3*o-a)*n+(4-6*o+3*a)*e+(1+3*t+3*o-3*a)*r+a*i)/6}function vo(t){var n=t.
length-1;return function(e){var r=e<=0?e=0:e>=1?(e=1,n-1):Math.floor(e*n),i=t[r],o=t[r+1],a=r>0?t[r-1]:2*i-o,u=r<n-1?t[r+
2]:2*o-i;return Oe((e-r/n)*n,a,i,o,u)}}function xo(t){var n=t.length;return function(e){var r=Math.floor(((e%=1)<0?++e:e)*
n),i=t[(r+n-1)%n],o=t[r%n],a=t[(r+1)%n],u=t[(r+2)%n];return Oe((e-r/n)*n,i,o,a,u)}}var On=t=>()=>t;function $e(t,n){return function(e){
return t+e*n}}function wo(t,n,e){return t=Math.pow(t,e),n=Math.pow(n,e)-t,e=1/e,function(r){return Math.pow(t+r*n,e)}}function $n(t,n){
var e=n-t;return e?$e(t,e>180||e<-180?e-360*Math.round(e/360):e):On(isNaN(t)?n:t)}function _o(t){return(t=+t)==1?L:function(n,e){
return e-n?wo(n,e,t):On(isNaN(n)?e:n)}}function L(t,n){var e=n-t;return e?$e(t,e):On(isNaN(t)?n:t)}var Dn=(function t(n){
var e=_o(n);function r(i,o){var a=e((i=Ot(i)).r,(o=Ot(o)).r),u=e(i.g,o.g),s=e(i.b,o.b),c=L(i.opacity,o.opacity);return function(l){
return i.r=a(l),i.g=u(l),i.b=s(l),i.opacity=c(l),i+""}}return r.gamma=t,r})(1);function De(t){return function(n){var e=n.
length,r=new Array(e),i=new Array(e),o=new Array(e),a,u;for(a=0;a<e;++a)u=Ot(n[a]),r[a]=u.r||0,i[a]=u.g||0,o[a]=u.b||0;return r=
t(r),i=t(i),o=t(o),u.opacity=1,function(s){return u.r=r(s),u.g=i(s),u.b=o(s),u+""}}}var Iu=De(vo),Su=De(xo);function at(t,n){return t=+t,n=+n,function(e){return t*(1-e)+n*e}}var Tn=/[-+]?(?:\d+\.?\d*|\.?\d+)(?:[eE][-+]?\d+)?/g,Sn=new RegExp(Tn.source,"g");function bo(t){return function(){return t}}
function Mo(t){return function(n){return t(n)+""}}function Re(t,n){var e=Tn.lastIndex=Sn.lastIndex=0,r,i,o,a=-1,u=[],s=[];
for(t=t+"",n=n+"";(r=Tn.exec(t))&&(i=Sn.exec(n));)(o=i.index)>e&&(o=n.slice(e,o),u[a]?u[a]+=o:u[++a]=o),(r=r[0])===(i=i[0])?
u[a]?u[a]+=i:u[++a]=i:(u[++a]=null,s.push({i:a,x:at(r,i)})),e=Sn.lastIndex;return e<n.length&&(o=n.slice(e),u[a]?u[a]+=o:
u[++a]=o),u.length<2?s[0]?Mo(s[0].x):bo(n):(n=s.length,function(c){for(var l=0,y;l<n;++l)u[(y=s[l]).i]=y.x(c);return u.join(
"")})}var Te=180/Math.PI,Cn={translateX:0,translateY:0,rotate:0,skewX:0,scaleX:1,scaleY:1};function Pe(t,n,e,r,i,o){var a,u,s;
return(a=Math.sqrt(t*t+n*n))&&(t/=a,n/=a),(s=t*e+n*r)&&(e-=t*s,r-=n*s),(u=Math.sqrt(e*e+r*r))&&(e/=u,r/=u,s/=u),t*r<n*e&&
(t=-t,n=-n,s=-s,a=-a),{translateX:i,translateY:o,rotate:Math.atan2(n,t)*Te,skewX:Math.atan(s)*Te,scaleX:a,scaleY:u}}var jt;
function No(t){let n=new(typeof DOMMatrix=="function"?DOMMatrix:WebKitCSSMatrix)(t+"");return n.isIdentity?Cn:Pe(n.a,n.b,
n.c,n.d,n.e,n.f)}function Ao(t){return t==null||(jt||(jt=document.createElementNS("http://www.w3.org/2000/svg","g")),jt.
setAttribute("transform",t),!(t=jt.transform.baseVal.consolidate()))?Cn:(t=t.matrix,Pe(t.a,t.b,t.c,t.d,t.e,t.f))}function Be(t,n,e,r){
function i(c){return c.length?c.pop()+" ":""}function o(c,l,y,h,p,b){if(c!==y||l!==h){var v=p.push("translate(",null,n,null,
e);b.push({i:v-4,x:at(c,y)},{i:v-2,x:at(l,h)})}else(y||h)&&p.push("translate("+y+n+h+e)}function a(c,l,y,h){c!==l?(c-l>180?
l+=360:l-c>180&&(c+=360),h.push({i:y.push(i(y)+"rotate(",null,r)-2,x:at(c,l)})):l&&y.push(i(y)+"rotate("+l+r)}function u(c,l,y,h){
c!==l?h.push({i:y.push(i(y)+"skewX(",null,r)-2,x:at(c,l)}):l&&y.push(i(y)+"skewX("+l+r)}function s(c,l,y,h,p,b){if(c!==y||
l!==h){var v=p.push(i(p)+"scale(",null,",",null,")");b.push({i:v-4,x:at(c,y)},{i:v-2,x:at(l,h)})}else(y!==1||h!==1)&&p.push(
i(p)+"scale("+y+","+h+")")}return function(c,l){var y=[],h=[];return c=t(c),l=t(l),o(c.translateX,c.translateY,l.translateX,
l.translateY,y,h),a(c.rotate,l.rotate,y,h),u(c.skewX,l.skewX,y,h),s(c.scaleX,c.scaleY,l.scaleX,l.scaleY,y,h),c=l=null,function(p){
for(var b=-1,v=h.length,d;++b<v;)y[(d=h[b]).i]=d.x(p);return y.join("")}}}var Xe=Be(No,"px, ","px)","deg)"),qe=Be(Ao,", ",
")",")"),ko=1e-12;function Ce(t){return((t=Math.exp(t))+1/t)/2}function Eo(t){return((t=Math.exp(t))-1/t)/2}function zo(t){
return((t=Math.exp(2*t))-1)/(t+1)}var Fe=(function t(n,e,r){function i(o,a){var u=o[0],s=o[1],c=o[2],l=a[0],y=a[1],h=a[2],
p=l-u,b=y-s,v=p*p+b*b,d,m;if(v<ko)m=Math.log(h/c)/n,d=function(z){return[u+z*p,s+z*b,c*Math.exp(n*z*m)]};else{var _=Math.
sqrt(v),k=(h*h-c*c+r*v)/(2*c*e*_),g=(h*h-c*c-r*v)/(2*h*e*_),M=Math.log(Math.sqrt(k*k+1)-k),E=Math.log(Math.sqrt(g*g+1)-g);
m=(E-M)/n,d=function(z){var T=z*m,D=Ce(M),$=c/(e*_)*(D*zo(n*T+M)-Eo(M));return[u+$*p,s+$*b,c*D/Ce(n*T+M)]}}return d.duration=
Math.abs(m)*1e3*n/Math.SQRT2,d}return i.rho=function(o){var a=Math.max(.001,+o),u=a*a,s=u*u;return t(a,u,s)},i})(Math.SQRT2,
2,4);function He(t){return function(n,e){var r=t((n=Qt(n)).h,(e=Qt(e)).h),i=L(n.s,e.s),o=L(n.l,e.l),a=L(n.opacity,e.opacity);
return function(u){return n.h=r(u),n.s=i(u),n.l=o(u),n.opacity=a(u),n+""}}}var Tu=He($n),Cu=He(L);function Ye(t){return function(n,e){var r=t((n=Zt(n)).h,(e=Zt(e)).h),i=L(n.c,e.c),o=L(n.l,e.l),a=L(n.opacity,e.opacity);
return function(u){return n.h=r(u),n.c=i(u),n.l=o(u),n.opacity=a(u),n+""}}}var Ou=Ye($n),$u=Ye(L);function Le(t){return(function n(e){
e=+e;function r(i,o){var a=t((i=Jt(i)).h,(o=Jt(o)).h),u=L(i.s,o.s),s=L(i.l,o.l),c=L(i.opacity,o.opacity);return function(l){
return i.h=a(l),i.s=u(l),i.l=s(Math.pow(l,e)),i.opacity=c(l),i+""}}return r.gamma=n,r})(1)}var Du=Le($n),Ru=Le(L);var At=0,Dt=0,$t=0,Ke=1e3,tn,Rt,nn=0,xt=0,rn=0,Pt=typeof performance=="object"&&performance.now?performance:Date,Ge=typeof window==
"object"&&window.requestAnimationFrame?window.requestAnimationFrame.bind(window):function(t){setTimeout(t,17)};function on(){
return xt||(Ge(Io),xt=Pt.now()+rn)}function Io(){xt=0}function en(){this._call=this._time=this._next=null}en.prototype=Bt.
prototype={constructor:en,restart:function(t,n,e){if(typeof t!="function")throw new TypeError("callback is not a functio\
n");e=(e==null?on():+e)+(n==null?0:+n),!this._next&&Rt!==this&&(Rt?Rt._next=this:tn=this,Rt=this),this._call=t,this._time=
e,Rn()},stop:function(){this._call&&(this._call=null,this._time=1/0,Rn())}};function Bt(t,n,e){var r=new en;return r.restart(
t,n,e),r}function So(){on(),++At;for(var t=tn,n;t;)(n=xt-t._time)>=0&&t._call.call(void 0,n),t=t._next;--At}function Ve(){
xt=(nn=Pt.now())+rn,At=Dt=0;try{So()}finally{At=0,Co(),xt=0}}function To(){var t=Pt.now(),n=t-nn;n>Ke&&(rn-=n,nn=t)}function Co(){
for(var t,n=tn,e,r=1/0;n;)n._call?(r>n._time&&(r=n._time),t=n,n=n._next):(e=n._next,n._next=null,n=t?t._next=e:tn=e);Rt=
t,Rn(r)}function Rn(t){if(!At){Dt&&(Dt=clearTimeout(Dt));var n=t-xt;n>24?(t<1/0&&(Dt=setTimeout(Ve,Math.ceil(t-Pt.now()-
rn)+1)),$t&&($t=clearInterval($t))):($t||(nn=Pt.now(),$t=setInterval(To,Ke)),At=1,Ge(Ve))}}function Pn(t,n,e){var r=new en;
return n=n==null?0:+n,r.restart(i=>{r.stop(),t(i+n)},n,e),r}function Qe(t){return((t*=2)<=1?t*t*t:(t-=2)*t*t+2)/2}var Bn=3,Xu=(function t(n){n=+n;function e(r){return Math.pow(r,n)}
return e.exponent=t,e})(Bn),qu=(function t(n){n=+n;function e(r){return 1-Math.pow(1-r,n)}return e.exponent=t,e})(Bn),Fu=(function t(n){
n=+n;function e(r){return((r*=2)<=1?Math.pow(r,n):2-Math.pow(2-r,n))/2}return e.exponent=t,e})(Bn),Oo=Math.PI,Hu=Oo/2;function an(t){return(Math.pow(2,-10*t)-.0009765625)*1.0009775171065494}var Ue=4/11,Yu=6/11,Lu=8/11,Vu=3/4,Ku=9/11,Gu=10/11,Uu=15/16,Qu=21/22,Zu=63/64,Wu=1/Ue/Ue;var Xn=1.70158,Ju=(function t(n){n=+n;function e(r){return(r=+r)*r*(n*(r-1)+r)}return e.overshoot=t,e})(Xn),ju=(function t(n){
n=+n;function e(r){return--r*r*((r+1)*n+r)+1}return e.overshoot=t,e})(Xn),ts=(function t(n){n=+n;function e(r){return((r*=
2)<1?r*r*((n+1)*r-n):(r-=2)*r*((n+1)*r+n)+2)/2}return e.overshoot=t,e})(Xn),kt=2*Math.PI,qn=1,Fn=.3,ns=(function t(n,e){
var r=Math.asin(1/(n=Math.max(1,n)))*(e/=kt);function i(o){return n*an(- --o)*Math.sin((r-o)/e)}return i.amplitude=function(o){
return t(o,e*kt)},i.period=function(o){return t(n,o)},i})(qn,Fn),es=(function t(n,e){var r=Math.asin(1/(n=Math.max(1,n)))*
(e/=kt);function i(o){return 1-n*an(o=+o)*Math.sin((o+r)/e)}return i.amplitude=function(o){return t(o,e*kt)},i.period=function(o){
return t(n,o)},i})(qn,Fn),rs=(function t(n,e){var r=Math.asin(1/(n=Math.max(1,n)))*(e/=kt);function i(o){return((o=o*2-1)<
0?n*an(-o)*Math.sin((r-o)/e):2-n*an(o)*Math.sin((r+o)/e))/2}return i.amplitude=function(o){return t(o,e*kt)},i.period=function(o){
return t(n,o)},i})(qn,Fn);var $o=it("start","end","cancel","interrupt"),Do=[],Je=0,Ze=1,Hn=2,un=3,We=4,Yn=5,sn=6;function cn(t,n,e,r,i,o){var a=t.
__transition;if(!a)t.__transition={};else if(e in a)return;Ro(t,e,{name:n,index:r,group:i,on:$o,tween:Do,time:o.time,delay:o.
delay,duration:o.duration,ease:o.ease,timer:null,state:Je})}function Ln(t,n){var e=W(t,n);if(e.state>Je)throw new Error(
"too late; already scheduled");return e}function nt(t,n){var e=W(t,n);if(e.state>un)throw new Error("too late; already r\
unning");return e}function W(t,n){var e=t.__transition;if(!e||!(e=e[n]))throw new Error("transition not found");return e}
function Ro(t,n,e){var r=t.__transition,i;r[n]=e,e.timer=Bt(o,0,e.time);function o(c){e.state=Ze,e.timer.restart(a,e.delay,
e.time),e.delay<=c&&a(c-e.delay)}function a(c){var l,y,h,p;if(e.state!==Ze)return s();for(l in r)if(p=r[l],p.name===e.name){
if(p.state===un)return Pn(a);p.state===We?(p.state=sn,p.timer.stop(),p.on.call("interrupt",t,t.__data__,p.index,p.group),
delete r[l]):+l<n&&(p.state=sn,p.timer.stop(),p.on.call("cancel",t,t.__data__,p.index,p.group),delete r[l])}if(Pn(function(){
e.state===un&&(e.state=We,e.timer.restart(u,e.delay,e.time),u(c))}),e.state=Hn,e.on.call("start",t,t.__data__,e.index,e.
group),e.state===Hn){for(e.state=un,i=new Array(h=e.tween.length),l=0,y=-1;l<h;++l)(p=e.tween[l].value.call(t,t.__data__,
e.index,e.group))&&(i[++y]=p);i.length=y+1}}function u(c){for(var l=c<e.duration?e.ease.call(null,c/e.duration):(e.timer.
restart(s),e.state=Yn,1),y=-1,h=i.length;++y<h;)i[y].call(t,l);e.state===Yn&&(e.on.call("end",t,t.__data__,e.index,e.group),
s())}function s(){e.state=sn,e.timer.stop(),delete r[n];for(var c in r)return;delete t.__transition}}function Et(t,n){var e=t.
__transition,r,i,o=!0,a;if(e){n=n==null?null:n+"";for(a in e){if((r=e[a]).name!==n){o=!1;continue}i=r.state>Hn&&r.state<
Yn,r.state=sn,r.timer.stop(),r.on.call(i?"interrupt":"cancel",t,t.__data__,r.index,r.group),delete e[a]}o&&delete t.__transition}}
function Po(t){return this.each(function(){Et(this,t)})}function Bo(t,n){var e,r;return function(){var i=nt(this,t),o=i.
tween;if(o!==e){r=e=o;for(var a=0,u=r.length;a<u;++a)if(r[a].name===n){r=r.slice(),r.splice(a,1);break}}i.tween=r}}function Xo(t,n,e){
var r,i;if(typeof e!="function")throw new Error;return function(){var o=nt(this,t),a=o.tween;if(a!==r){i=(r=a).slice();for(var u={
name:n,value:e},s=0,c=i.length;s<c;++s)if(i[s].name===n){i[s]=u;break}s===c&&i.push(u)}o.tween=i}}function qo(t,n){var e=this.
_id;if(t+="",arguments.length<2){for(var r=W(this.node(),e).tween,i=0,o=r.length,a;i<o;++i)if((a=r[i]).name===t)return a.
value;return null}return this.each((n==null?Bo:Xo)(e,t,n))}function Vn(t,n,e){var r=t._id;return t.each(function(){var i=nt(
this,r);(i.value||(i.value={}))[n]=e.apply(this,arguments)}),function(i){return W(i,r).value[n]}}function je(t,n){var e;
return(typeof n=="number"?at:n instanceof vt?Dn:(e=vt(n))?(n=e,Dn):Re)(t,n)}function Fo(t){return function(){this.removeAttribute(
t)}}function Ho(t){return function(){this.removeAttributeNS(t.space,t.local)}}function Yo(t,n,e){var r,i=e+"",o;return function(){
var a=this.getAttribute(t);return a===i?null:a===r?o:o=n(r=a,e)}}function Lo(t,n,e){var r,i=e+"",o;return function(){var a=this.
getAttributeNS(t.space,t.local);return a===i?null:a===r?o:o=n(r=a,e)}}function Vo(t,n,e){var r,i,o;return function(){var a,
u=e(this),s;return u==null?void this.removeAttribute(t):(a=this.getAttribute(t),s=u+"",a===s?null:a===r&&s===i?o:(i=s,o=
n(r=a,u)))}}function Ko(t,n,e){var r,i,o;return function(){var a,u=e(this),s;return u==null?void this.removeAttributeNS(
t.space,t.local):(a=this.getAttributeNS(t.space,t.local),s=u+"",a===s?null:a===r&&s===i?o:(i=s,o=n(r=a,u)))}}function Go(t,n){
var e=zt(t),r=e==="transform"?qe:je;return this.attrTween(t,typeof n=="function"?(e.local?Ko:Vo)(e,r,Vn(this,"attr."+t,n)):
n==null?(e.local?Ho:Fo)(e):(e.local?Lo:Yo)(e,r,n))}function Uo(t,n){return function(e){this.setAttribute(t,n.call(this,e))}}
function Qo(t,n){return function(e){this.setAttributeNS(t.space,t.local,n.call(this,e))}}function Zo(t,n){var e,r;function i(){
var o=n.apply(this,arguments);return o!==r&&(e=(r=o)&&Qo(t,o)),e}return i._value=n,i}function Wo(t,n){var e,r;function i(){
var o=n.apply(this,arguments);return o!==r&&(e=(r=o)&&Uo(t,o)),e}return i._value=n,i}function Jo(t,n){var e="attr."+t;if(arguments.
length<2)return(e=this.tween(e))&&e._value;if(n==null)return this.tween(e,null);if(typeof n!="function")throw new Error;
var r=zt(t);return this.tween(e,(r.local?Zo:Wo)(r,n))}function jo(t,n){return function(){Ln(this,t).delay=+n.apply(this,
arguments)}}function ta(t,n){return n=+n,function(){Ln(this,t).delay=n}}function na(t){var n=this._id;return arguments.length?
this.each((typeof t=="function"?jo:ta)(n,t)):W(this.node(),n).delay}function ea(t,n){return function(){nt(this,t).duration=
+n.apply(this,arguments)}}function ra(t,n){return n=+n,function(){nt(this,t).duration=n}}function ia(t){var n=this._id;return arguments.
length?this.each((typeof t=="function"?ea:ra)(n,t)):W(this.node(),n).duration}function oa(t,n){if(typeof n!="function")throw new Error;
return function(){nt(this,t).ease=n}}function aa(t){var n=this._id;return arguments.length?this.each(oa(n,t)):W(this.node(),
n).ease}function ua(t,n){return function(){var e=n.apply(this,arguments);if(typeof e!="function")throw new Error;nt(this,
t).ease=e}}function sa(t){if(typeof t!="function")throw new Error;return this.each(ua(this._id,t))}function ca(t){typeof t!=
"function"&&(t=yn(t));for(var n=this._groups,e=n.length,r=new Array(e),i=0;i<e;++i)for(var o=n[i],a=o.length,u=r[i]=[],s,
c=0;c<a;++c)(s=o[c])&&t.call(s,s.__data__,c,o)&&u.push(s);return new st(r,this._parents,this._name,this._id)}function la(t){
if(t._id!==this._id)throw new Error;for(var n=this._groups,e=t._groups,r=n.length,i=e.length,o=Math.min(r,i),a=new Array(
r),u=0;u<o;++u)for(var s=n[u],c=e[u],l=s.length,y=a[u]=new Array(l),h,p=0;p<l;++p)(h=s[p]||c[p])&&(y[p]=h);for(;u<r;++u)
a[u]=n[u];return new st(a,this._parents,this._name,this._id)}function fa(t){return(t+"").trim().split(/^|\s+/).every(function(n){
var e=n.indexOf(".");return e>=0&&(n=n.slice(0,e)),!n||n==="start"})}function ha(t,n,e){var r,i,o=fa(n)?Ln:nt;return function(){
var a=o(this,t),u=a.on;u!==r&&(i=(r=u).copy()).on(n,e),a.on=i}}function pa(t,n){var e=this._id;return arguments.length<2?
W(this.node(),e).on.on(t):this.each(ha(e,t,n))}function ga(t){return function(){var n=this.parentNode;for(var e in this.
__transition)if(+e!==t)return;n&&n.removeChild(this)}}function ma(){return this.on("end.remove",ga(this._id))}function ya(t){
var n=this._name,e=this._id;typeof t!="function"&&(t=Yt(t));for(var r=this._groups,i=r.length,o=new Array(i),a=0;a<i;++a)
for(var u=r[a],s=u.length,c=o[a]=new Array(s),l,y,h=0;h<s;++h)(l=u[h])&&(y=t.call(l,l.__data__,h,u))&&("__data__"in l&&(y.
__data__=l.__data__),c[h]=y,cn(c[h],n,e,h,c,W(l,e)));return new st(o,this._parents,n,e)}function da(t){var n=this._name,
e=this._id;typeof t!="function"&&(t=mn(t));for(var r=this._groups,i=r.length,o=[],a=[],u=0;u<i;++u)for(var s=r[u],c=s.length,
l,y=0;y<c;++y)if(l=s[y]){for(var h=t.call(l,l.__data__,y,s),p,b=W(l,e),v=0,d=h.length;v<d;++v)(p=h[v])&&cn(p,n,e,v,h,b);
o.push(h),a.push(l)}return new st(o,a,n,e)}var va=pt.prototype.constructor;function xa(){return new va(this._groups,this.
_parents)}function wa(t,n){var e,r,i;return function(){var o=ht(this,t),a=(this.style.removeProperty(t),ht(this,t));return o===
a?null:o===e&&a===r?i:i=n(e=o,r=a)}}function tr(t){return function(){this.style.removeProperty(t)}}function _a(t,n,e){var r,
i=e+"",o;return function(){var a=ht(this,t);return a===i?null:a===r?o:o=n(r=a,e)}}function ba(t,n,e){var r,i,o;return function(){
var a=ht(this,t),u=e(this),s=u+"";return u==null&&(s=u=(this.style.removeProperty(t),ht(this,t))),a===s?null:a===r&&s===
i?o:(i=s,o=n(r=a,u))}}function Ma(t,n){var e,r,i,o="style."+n,a="end."+o,u;return function(){var s=nt(this,t),c=s.on,l=s.
value[o]==null?u||(u=tr(n)):void 0;(c!==e||i!==l)&&(r=(e=c).copy()).on(a,i=l),s.on=r}}function Na(t,n,e){var r=(t+="")==
"transform"?Xe:je;return n==null?this.styleTween(t,wa(t,r)).on("end.style."+t,tr(t)):typeof n=="function"?this.styleTween(
t,ba(t,r,Vn(this,"style."+t,n))).each(Ma(this._id,t)):this.styleTween(t,_a(t,r,n),e).on("end.style."+t,null)}function Aa(t,n,e){
return function(r){this.style.setProperty(t,n.call(this,r),e)}}function ka(t,n,e){var r,i;function o(){var a=n.apply(this,
arguments);return a!==i&&(r=(i=a)&&Aa(t,a,e)),r}return o._value=n,o}function Ea(t,n,e){var r="style."+(t+="");if(arguments.
length<2)return(r=this.tween(r))&&r._value;if(n==null)return this.tween(r,null);if(typeof n!="function")throw new Error;
return this.tween(r,ka(t,n,e??""))}function za(t){return function(){this.textContent=t}}function Ia(t){return function(){
var n=t(this);this.textContent=n??""}}function Sa(t){return this.tween("text",typeof t=="function"?Ia(Vn(this,"text",t)):
za(t==null?"":t+""))}function Ta(t){return function(n){this.textContent=t.call(this,n)}}function Ca(t){var n,e;function r(){
var i=t.apply(this,arguments);return i!==e&&(n=(e=i)&&Ta(i)),n}return r._value=t,r}function Oa(t){var n="text";if(arguments.
length<1)return(n=this.tween(n))&&n._value;if(t==null)return this.tween(n,null);if(typeof t!="function")throw new Error;
return this.tween(n,Ca(t))}function $a(){for(var t=this._name,n=this._id,e=nr(),r=this._groups,i=r.length,o=0;o<i;++o)for(var a=r[o],
u=a.length,s,c=0;c<u;++c)if(s=a[c]){var l=W(s,n);cn(s,t,e,c,a,{time:l.time+l.delay+l.duration,delay:0,duration:l.duration,
ease:l.ease})}return new st(r,this._parents,t,e)}function Da(){var t,n,e=this,r=e._id,i=e.size();return new Promise(function(o,a){
var u={value:a},s={value:function(){--i===0&&o()}};e.each(function(){var c=nt(this,r),l=c.on;l!==t&&(n=(t=l).copy(),n._.
cancel.push(u),n._.interrupt.push(u),n._.end.push(s)),c.on=n}),i===0&&o()})}var Ra=0;function st(t,n,e,r){this._groups=t,
this._parents=n,this._name=e,this._id=r}function Pa(t){return pt().transition(t)}function nr(){return++Ra}var ut=pt.prototype;
st.prototype=Pa.prototype={constructor:st,select:ya,selectAll:da,selectChild:ut.selectChild,selectChildren:ut.selectChildren,
filter:ca,merge:la,selection:xa,transition:$a,call:ut.call,nodes:ut.nodes,node:ut.node,size:ut.size,empty:ut.empty,each:ut.
each,on:pa,attr:Go,attrTween:Jo,style:Na,styleTween:Ea,text:Sa,textTween:Oa,remove:ma,tween:qo,delay:na,duration:ia,ease:aa,
easeVarying:sa,end:Da,[Symbol.iterator]:ut[Symbol.iterator]};var Ba={time:null,delay:0,duration:250,ease:Qe};function Xa(t,n){
for(var e;!(e=t.__transition)||!(e=e[n]);)if(!(t=t.parentNode))throw new Error(`transition ${n} not found`);return e}function qa(t){
var n,e;t instanceof st?(n=t._id,t=t._name):(n=nr(),(e=Ba).time=on(),t=t==null?null:t+"");for(var r=this._groups,i=r.length,
o=0;o<i;++o)for(var a=r[o],u=a.length,s,c=0;c<u;++c)(s=a[c])&&cn(s,t,n,c,a,e||Xa(s,n));return new st(r,this._parents,t,n)}
pt.prototype.interrupt=Po;pt.prototype.transition=qa;var{abs:ps,max:gs,min:ms}=Math;function er(t){return[+t[0],+t[1]]}function Fa(t){return[er(t[0]),er(t[1])]}var ys={name:"\
x",handles:["w","e"].map(Kn),input:function(t,n){return t==null?null:[[+t[0],n[0][1]],[+t[1],n[1][1]]]},output:function(t){
return t&&[t[0][0],t[1][0]]}},ds={name:"y",handles:["n","s"].map(Kn),input:function(t,n){return t==null?null:[[n[0][0],+t[0]],
[n[1][0],+t[1]]]},output:function(t){return t&&[t[0][1],t[1][1]]}},vs={name:"xy",handles:["n","w","e","s","nw","ne","sw",
"se"].map(Kn),input:function(t){return t==null?null:Fa(t)},output:function(t){return t}};function Kn(t){return{type:t}}function Ha(t){let n=+this._x.call(null,t),e=+this._y.call(null,t);return ir(this.cover(n,e),n,e,t)}function ir(t,n,e,r){
if(isNaN(n)||isNaN(e))return t;var i,o=t._root,a={data:r},u=t._x0,s=t._y0,c=t._x1,l=t._y1,y,h,p,b,v,d,m,_;if(!o)return t.
_root=a,t;for(;o.length;)if((v=n>=(y=(u+c)/2))?u=y:c=y,(d=e>=(h=(s+l)/2))?s=h:l=h,i=o,!(o=o[m=d<<1|v]))return i[m]=a,t;if(p=
+t._x.call(null,o.data),b=+t._y.call(null,o.data),n===p&&e===b)return a.next=o,i?i[m]=a:t._root=a,t;do i=i?i[m]=new Array(
4):t._root=new Array(4),(v=n>=(y=(u+c)/2))?u=y:c=y,(d=e>=(h=(s+l)/2))?s=h:l=h;while((m=d<<1|v)===(_=(b>=h)<<1|p>=y));return i[_]=
o,i[m]=a,t}function Ya(t){Array.isArray(t)||(t=Array.from(t));let n=t.length,e=new Float64Array(n),r=new Float64Array(n),
i=1/0,o=i,a=-i,u=a;for(let s=0,c,l,y;s<n;++s){if(isNaN(l=+this._x.call(null,c=t[s]))||isNaN(y=+this._y.call(null,c))){e[s]=
NaN;continue}e[s]=l,r[s]=y,l<i&&(i=l),l>a&&(a=l),y<o&&(o=y),y>u&&(u=y)}if(i>a||o>u)return this;this.cover(i,o).cover(a,u);
for(let s=0;s<n;++s)ir(this,e[s],r[s],t[s]);return this}function La(t,n){if(isNaN(t=+t)||isNaN(n=+n))return this;var e=this.
_x0,r=this._y0,i=this._x1,o=this._y1;if(isNaN(e))i=(e=Math.floor(t))+1,o=(r=Math.floor(n))+1;else{for(var a=i-e||1,u=this.
_root,s,c;e>t||t>=i||r>n||n>=o;)switch(c=(n<r)<<1|t<e,s=new Array(4),s[c]=u,u=s,a*=2,c){case 0:i=e+a,o=r+a;break;case 1:
e=i-a,o=r+a;break;case 2:i=e+a,r=o-a;break;case 3:e=i-a,r=o-a;break}this._root&&this._root.length&&(this._root=u)}return this.
_x0=e,this._y0=r,this._x1=i,this._y1=o,this}function Va(){var t=[];return this.visit(function(n){if(!n.length)do t.push(
n.data);while(n=n.next)}),t}function Ka(t){return arguments.length?this.cover(+t[0][0],+t[0][1]).cover(+t[1][0],+t[1][1]):
isNaN(this._x0)?void 0:[[this._x0,this._y0],[this._x1,this._y1]]}function F(t,n,e,r,i){this.node=t,this.x0=n,this.y0=e,this.
x1=r,this.y1=i}function Ga(t,n,e){var r,i=this._x0,o=this._y0,a,u,s,c,l=this._x1,y=this._y1,h=[],p=this._root,b,v;for(p&&
h.push(new F(p,i,o,l,y)),e==null?e=1/0:(i=t-e,o=n-e,l=t+e,y=n+e,e*=e);b=h.pop();)if(!(!(p=b.node)||(a=b.x0)>l||(u=b.y0)>
y||(s=b.x1)<i||(c=b.y1)<o))if(p.length){var d=(a+s)/2,m=(u+c)/2;h.push(new F(p[3],d,m,s,c),new F(p[2],a,m,d,c),new F(p[1],
d,u,s,m),new F(p[0],a,u,d,m)),(v=(n>=m)<<1|t>=d)&&(b=h[h.length-1],h[h.length-1]=h[h.length-1-v],h[h.length-1-v]=b)}else{
var _=t-+this._x.call(null,p.data),k=n-+this._y.call(null,p.data),g=_*_+k*k;if(g<e){var M=Math.sqrt(e=g);i=t-M,o=n-M,l=t+
M,y=n+M,r=p.data}}return r}function Ua(t){if(isNaN(l=+this._x.call(null,t))||isNaN(y=+this._y.call(null,t)))return this;
var n,e=this._root,r,i,o,a=this._x0,u=this._y0,s=this._x1,c=this._y1,l,y,h,p,b,v,d,m;if(!e)return this;if(e.length)for(;;){
if((b=l>=(h=(a+s)/2))?a=h:s=h,(v=y>=(p=(u+c)/2))?u=p:c=p,n=e,!(e=e[d=v<<1|b]))return this;if(!e.length)break;(n[d+1&3]||
n[d+2&3]||n[d+3&3])&&(r=n,m=d)}for(;e.data!==t;)if(i=e,!(e=e.next))return this;return(o=e.next)&&delete e.next,i?(o?i.next=
o:delete i.next,this):n?(o?n[d]=o:delete n[d],(e=n[0]||n[1]||n[2]||n[3])&&e===(n[3]||n[2]||n[1]||n[0])&&!e.length&&(r?r[m]=
e:this._root=e),this):(this._root=o,this)}function Qa(t){for(var n=0,e=t.length;n<e;++n)this.remove(t[n]);return this}function Za(){
return this._root}function Wa(){var t=0;return this.visit(function(n){if(!n.length)do++t;while(n=n.next)}),t}function Ja(t){
var n=[],e,r=this._root,i,o,a,u,s;for(r&&n.push(new F(r,this._x0,this._y0,this._x1,this._y1));e=n.pop();)if(!t(r=e.node,
o=e.x0,a=e.y0,u=e.x1,s=e.y1)&&r.length){var c=(o+u)/2,l=(a+s)/2;(i=r[3])&&n.push(new F(i,c,l,u,s)),(i=r[2])&&n.push(new F(
i,o,l,c,s)),(i=r[1])&&n.push(new F(i,c,a,u,l)),(i=r[0])&&n.push(new F(i,o,a,c,l))}return this}function ja(t){var n=[],e=[],
r;for(this._root&&n.push(new F(this._root,this._x0,this._y0,this._x1,this._y1));r=n.pop();){var i=r.node;if(i.length){var o,
a=r.x0,u=r.y0,s=r.x1,c=r.y1,l=(a+s)/2,y=(u+c)/2;(o=i[0])&&n.push(new F(o,a,u,l,y)),(o=i[1])&&n.push(new F(o,l,u,s,y)),(o=
i[2])&&n.push(new F(o,a,y,l,c)),(o=i[3])&&n.push(new F(o,l,y,s,c))}e.push(r)}for(;r=e.pop();)t(r.node,r.x0,r.y0,r.x1,r.y1);
return this}function tu(t){return t[0]}function nu(t){return arguments.length?(this._x=t,this):this._x}function eu(t){return t[1]}
function ru(t){return arguments.length?(this._y=t,this):this._y}function ln(t,n,e){var r=new Gn(n??tu,e??eu,NaN,NaN,NaN,
NaN);return t==null?r:r.addAll(t)}function Gn(t,n,e,r,i,o){this._x=t,this._y=n,this._x0=e,this._y0=r,this._x1=i,this._y1=
o,this._root=void 0}function rr(t){for(var n={data:t.data},e=n;t=t.next;)e=e.next={data:t.data};return n}var H=ln.prototype=
Gn.prototype;H.copy=function(){var t=new Gn(this._x,this._y,this._x0,this._y0,this._x1,this._y1),n=this._root,e,r;if(!n)
return t;if(!n.length)return t._root=rr(n),t;for(e=[{source:n,target:t._root=new Array(4)}];n=e.pop();)for(var i=0;i<4;++i)
(r=n.source[i])&&(r.length?e.push({source:r,target:n.target[i]=new Array(4)}):n.target[i]=rr(r));return t};H.add=Ha;H.addAll=
Ya;H.cover=La;H.data=Va;H.extent=Ka;H.find=Ga;H.remove=Ua;H.removeAll=Qa;H.root=Za;H.size=Wa;H.visit=Ja;H.visitAfter=ja;
H.x=nu;H.y=ru;function Y(t){return function(){return t}}function ft(t){return(t()-.5)*1e-6}function iu(t){return t.x+t.vx}function ou(t){
return t.y+t.vy}function ur(t){var n,e,r,i=1,o=1;typeof t!="function"&&(t=Y(t==null?1:+t));function a(){for(var c,l=n.length,
y,h,p,b,v,d,m=0;m<o;++m)for(y=ln(n,iu,ou).visitAfter(u),c=0;c<l;++c)h=n[c],v=e[h.index],d=v*v,p=h.x+h.vx,b=h.y+h.vy,y.visit(
_);function _(k,g,M,E,z){var T=k.data,D=k.r,$=v+D;if(T){if(T.index>h.index){var P=p-T.x-T.vx,x=b-T.y-T.vy,I=P*P+x*x;I<$*
$&&(P===0&&(P=ft(r),I+=P*P),x===0&&(x=ft(r),I+=x*x),I=($-(I=Math.sqrt(I)))/I*i,h.vx+=(P*=I)*($=(D*=D)/(d+D)),h.vy+=(x*=I)*
$,T.vx-=P*($=1-$),T.vy-=x*$)}return}return g>p+$||E<p-$||M>b+$||z<b-$}}function u(c){if(c.data)return c.r=e[c.data.index];
for(var l=c.r=0;l<4;++l)c[l]&&c[l].r>c.r&&(c.r=c[l].r)}function s(){if(n){var c,l=n.length,y;for(e=new Array(l),c=0;c<l;++c)
y=n[c],e[y.index]=+t(y,c,n)}}return a.initialize=function(c,l){n=c,r=l,s()},a.iterations=function(c){return arguments.length?
(o=+c,a):o},a.strength=function(c){return arguments.length?(i=+c,a):i},a.radius=function(c){return arguments.length?(t=typeof c==
"function"?c:Y(+c),s(),a):t},a}function au(t){return t.index}function or(t,n){var e=t.get(n);if(!e)throw new Error("node\
 not found: "+n);return e}function sr(t){var n=au,e=y,r,i=Y(30),o,a,u,s,c,l=1;t==null&&(t=[]);function y(d){return 1/Math.
min(u[d.source.index],u[d.target.index])}function h(d){for(var m=0,_=t.length;m<l;++m)for(var k=0,g,M,E,z,T,D,$;k<_;++k)
g=t[k],M=g.source,E=g.target,z=E.x+E.vx-M.x-M.vx||ft(c),T=E.y+E.vy-M.y-M.vy||ft(c),D=Math.sqrt(z*z+T*T),D=(D-o[k])/D*d*r[k],
z*=D,T*=D,E.vx-=z*($=s[k]),E.vy-=T*$,M.vx+=z*($=1-$),M.vy+=T*$}function p(){if(a){var d,m=a.length,_=t.length,k=new Map(
a.map((M,E)=>[n(M,E,a),M])),g;for(d=0,u=new Array(m);d<_;++d)g=t[d],g.index=d,typeof g.source!="object"&&(g.source=or(k,
g.source)),typeof g.target!="object"&&(g.target=or(k,g.target)),u[g.source.index]=(u[g.source.index]||0)+1,u[g.target.index]=
(u[g.target.index]||0)+1;for(d=0,s=new Array(_);d<_;++d)g=t[d],s[d]=u[g.source.index]/(u[g.source.index]+u[g.target.index]);
r=new Array(_),b(),o=new Array(_),v()}}function b(){if(a)for(var d=0,m=t.length;d<m;++d)r[d]=+e(t[d],d,t)}function v(){if(a)
for(var d=0,m=t.length;d<m;++d)o[d]=+i(t[d],d,t)}return h.initialize=function(d,m){a=d,c=m,p()},h.links=function(d){return arguments.
length?(t=d,p(),h):t},h.id=function(d){return arguments.length?(n=d,h):n},h.iterations=function(d){return arguments.length?
(l=+d,h):l},h.strength=function(d){return arguments.length?(e=typeof d=="function"?d:Y(+d),b(),h):e},h.distance=function(d){
return arguments.length?(i=typeof d=="function"?d:Y(+d),v(),h):i},h}var uu=1664525,su=1013904223,ar=4294967296;function cu(){
let t=1;return()=>(t=(uu*t+su)%ar)/ar}function lu(t){return t.x}function fu(t){return t.y}var hu=10,pu=Math.PI*(3-Math.sqrt(
5));function cr(t){var n,e=1,r=.001,i=1-Math.pow(r,1/300),o=0,a=.6,u=new Map,s=Bt(y),c=it("tick","end"),l=cu();t==null&&
(t=[]);function y(){h(),c.call("tick",n),e<r&&(s.stop(),c.call("end",n))}function h(v){var d,m=t.length,_;v===void 0&&(v=
1);for(var k=0;k<v;++k)for(e+=(o-e)*i,u.forEach(function(g){g(e)}),d=0;d<m;++d)_=t[d],_.fx==null?_.x+=_.vx*=a:(_.x=_.fx,
_.vx=0),_.fy==null?_.y+=_.vy*=a:(_.y=_.fy,_.vy=0);return n}function p(){for(var v=0,d=t.length,m;v<d;++v){if(m=t[v],m.index=
v,m.fx!=null&&(m.x=m.fx),m.fy!=null&&(m.y=m.fy),isNaN(m.x)||isNaN(m.y)){var _=hu*Math.sqrt(.5+v),k=v*pu;m.x=_*Math.cos(k),
m.y=_*Math.sin(k)}(isNaN(m.vx)||isNaN(m.vy))&&(m.vx=m.vy=0)}}function b(v){return v.initialize&&v.initialize(t,l),v}return p(),
n={tick:h,restart:function(){return s.restart(y),n},stop:function(){return s.stop(),n},nodes:function(v){return arguments.
length?(t=v,p(),u.forEach(b),n):t},alpha:function(v){return arguments.length?(e=+v,n):e},alphaMin:function(v){return arguments.
length?(r=+v,n):r},alphaDecay:function(v){return arguments.length?(i=+v,n):+i},alphaTarget:function(v){return arguments.
length?(o=+v,n):o},velocityDecay:function(v){return arguments.length?(a=1-v,n):1-a},randomSource:function(v){return arguments.
length?(l=v,u.forEach(b),n):l},force:function(v,d){return arguments.length>1?(d==null?u.delete(v):u.set(v,b(d)),n):u.get(
v)},find:function(v,d,m){var _=0,k=t.length,g,M,E,z,T;for(m==null?m=1/0:m*=m,_=0;_<k;++_)z=t[_],g=v-z.x,M=d-z.y,E=g*g+M*
M,E<m&&(T=z,m=E);return T},on:function(v,d){return arguments.length>1?(c.on(v,d),n):c.on(v)}}}function lr(){var t,n,e,r,
i=Y(-30),o,a=1,u=1/0,s=.81;function c(p){var b,v=t.length,d=ln(t,lu,fu).visitAfter(y);for(r=p,b=0;b<v;++b)n=t[b],d.visit(
h)}function l(){if(t){var p,b=t.length,v;for(o=new Array(b),p=0;p<b;++p)v=t[p],o[v.index]=+i(v,p,t)}}function y(p){var b=0,
v,d,m=0,_,k,g;if(p.length){for(_=k=g=0;g<4;++g)(v=p[g])&&(d=Math.abs(v.value))&&(b+=v.value,m+=d,_+=d*v.x,k+=d*v.y);p.x=
_/m,p.y=k/m}else{v=p,v.x=v.data.x,v.y=v.data.y;do b+=o[v.data.index];while(v=v.next)}p.value=b}function h(p,b,v,d){if(!p.
value)return!0;var m=p.x-n.x,_=p.y-n.y,k=d-b,g=m*m+_*_;if(k*k/s<g)return g<u&&(m===0&&(m=ft(e),g+=m*m),_===0&&(_=ft(e),g+=
_*_),g<a&&(g=Math.sqrt(a*g)),n.vx+=m*p.value*r/g,n.vy+=_*p.value*r/g),!0;if(p.length||g>=u)return;(p.data!==n||p.next)&&
(m===0&&(m=ft(e),g+=m*m),_===0&&(_=ft(e),g+=_*_),g<a&&(g=Math.sqrt(a*g)));do p.data!==n&&(k=o[p.data.index]*r/g,n.vx+=m*
k,n.vy+=_*k);while(p=p.next)}return c.initialize=function(p,b){t=p,e=b,l()},c.strength=function(p){return arguments.length?
(i=typeof p=="function"?p:Y(+p),l(),c):i},c.distanceMin=function(p){return arguments.length?(a=p*p,c):Math.sqrt(a)},c.distanceMax=
function(p){return arguments.length?(u=p*p,c):Math.sqrt(u)},c.theta=function(p){return arguments.length?(s=p*p,c):Math.sqrt(
s)},c}function fr(t){var n=Y(.1),e,r,i;typeof t!="function"&&(t=Y(t==null?0:+t));function o(u){for(var s=0,c=e.length,l;s<c;++s)
l=e[s],l.vx+=(i[s]-l.x)*r[s]*u}function a(){if(e){var u,s=e.length;for(r=new Array(s),i=new Array(s),u=0;u<s;++u)r[u]=isNaN(
i[u]=+t(e[u],u,e))?0:+n(e[u],u,e)}}return o.initialize=function(u){e=u,a()},o.strength=function(u){return arguments.length?
(n=typeof u=="function"?u:Y(+u),a(),o):n},o.x=function(u){return arguments.length?(t=typeof u=="function"?u:Y(+u),a(),o):
t},o}function hr(t){var n=Y(.1),e,r,i;typeof t!="function"&&(t=Y(t==null?0:+t));function o(u){for(var s=0,c=e.length,l;s<
c;++s)l=e[s],l.vy+=(i[s]-l.y)*r[s]*u}function a(){if(e){var u,s=e.length;for(r=new Array(s),i=new Array(s),u=0;u<s;++u)r[u]=
isNaN(i[u]=+t(e[u],u,e))?0:+n(e[u],u,e)}}return o.initialize=function(u){e=u,a()},o.strength=function(u){return arguments.
length?(n=typeof u=="function"?u:Y(+u),a(),o):n},o.y=function(u){return arguments.length?(t=typeof u=="function"?u:Y(+u),
a(),o):t},o}var fn=t=>()=>t;function gu(t,{sourceEvent:n,target:e,transform:r,dispatch:i}){Object.defineProperties(this,{type:{value:t,
enumerable:!0,configurable:!0},sourceEvent:{value:n,enumerable:!0,configurable:!0},target:{value:e,enumerable:!0,configurable:!0},
transform:{value:r,enumerable:!0,configurable:!0},_:{value:i}})}function ct(t,n,e){this.k=t,this.x=n,this.y=e}ct.prototype=
{constructor:ct,scale:function(t){return t===1?this:new ct(this.k*t,this.x,this.y)},translate:function(t,n){return t===0&
n===0?this:new ct(this.k,this.x+this.k*t,this.y+this.k*n)},apply:function(t){return[t[0]*this.k+this.x,t[1]*this.k+this.
y]},applyX:function(t){return t*this.k+this.x},applyY:function(t){return t*this.k+this.y},invert:function(t){return[(t[0]-
this.x)/this.k,(t[1]-this.y)/this.k]},invertX:function(t){return(t-this.x)/this.k},invertY:function(t){return(t-this.y)/
this.k},rescaleX:function(t){return t.copy().domain(t.range().map(this.invertX,this).map(t.invert,t))},rescaleY:function(t){
return t.copy().domain(t.range().map(this.invertY,this).map(t.invert,t))},toString:function(){return"translate("+this.x+
","+this.y+") scale("+this.k+")"}};var qt=new ct(1,0,0);mu.prototype=ct.prototype;function mu(t){for(;!t.__zoom;)if(!(t=
t.parentNode))return qt;return t.__zoom}function Un(t){t.stopImmediatePropagation()}function Xt(t){t.preventDefault(),t.
stopImmediatePropagation()}function yu(t){return(!t.ctrlKey||t.type==="wheel")&&!t.button}function du(){var t=this;return t instanceof
SVGElement?(t=t.ownerSVGElement||t,t.hasAttribute("viewBox")?(t=t.viewBox.baseVal,[[t.x,t.y],[t.x+t.width,t.y+t.height]]):
[[0,0],[t.width.baseVal.value,t.height.baseVal.value]]):[[0,0],[t.clientWidth,t.clientHeight]]}function pr(){return this.
__zoom||qt}function vu(t){return-t.deltaY*(t.deltaMode===1?.05:t.deltaMode?1:.002)*(t.ctrlKey?10:1)}function xu(){return navigator.
maxTouchPoints||"ontouchstart"in this}function wu(t,n,e){var r=t.invertX(n[0][0])-e[0][0],i=t.invertX(n[1][0])-e[1][0],o=t.
invertY(n[0][1])-e[0][1],a=t.invertY(n[1][1])-e[1][1];return t.translate(i>r?(r+i)/2:Math.min(0,r)||Math.max(0,i),a>o?(o+
a)/2:Math.min(0,o)||Math.max(0,a))}function gr(){var t=yu,n=du,e=wu,r=vu,i=xu,o=[0,1/0],a=[[-1/0,-1/0],[1/0,1/0]],u=250,
s=Fe,c=it("start","zoom","end"),l,y,h,p=500,b=150,v=0,d=10;function m(f){f.property("__zoom",pr).on("wheel.zoom",T,{passive:!1}).
on("mousedown.zoom",D).on("dblclick.zoom",$).filter(i).on("touchstart.zoom",P).on("touchmove.zoom",x).on("touchend.zoom \
touchcancel.zoom",I).style("-webkit-tap-highlight-color","rgba(0,0,0,0)")}m.transform=function(f,N,w,A){var S=f.selection?
f.selection():f;S.property("__zoom",pr),f!==S?M(f,N,w,A):S.interrupt().each(function(){E(this,arguments).event(A).start().
zoom(null,typeof N=="function"?N.apply(this,arguments):N).end()})},m.scaleBy=function(f,N,w,A){m.scaleTo(f,function(){var S=this.
__zoom.k,C=typeof N=="function"?N.apply(this,arguments):N;return S*C},w,A)},m.scaleTo=function(f,N,w,A){m.transform(f,function(){
var S=n.apply(this,arguments),C=this.__zoom,O=w==null?g(S):typeof w=="function"?w.apply(this,arguments):w,R=C.invert(O),
B=typeof N=="function"?N.apply(this,arguments):N;return e(k(_(C,B),O,R),S,a)},w,A)},m.translateBy=function(f,N,w,A){m.transform(
f,function(){return e(this.__zoom.translate(typeof N=="function"?N.apply(this,arguments):N,typeof w=="function"?w.apply(
this,arguments):w),n.apply(this,arguments),a)},null,A)},m.translateTo=function(f,N,w,A,S){m.transform(f,function(){var C=n.
apply(this,arguments),O=this.__zoom,R=A==null?g(C):typeof A=="function"?A.apply(this,arguments):A;return e(qt.translate(
R[0],R[1]).scale(O.k).translate(typeof N=="function"?-N.apply(this,arguments):-N,typeof w=="function"?-w.apply(this,arguments):
-w),C,a)},A,S)};function _(f,N){return N=Math.max(o[0],Math.min(o[1],N)),N===f.k?f:new ct(N,f.x,f.y)}function k(f,N,w){var A=N[0]-
w[0]*f.k,S=N[1]-w[1]*f.k;return A===f.x&&S===f.y?f:new ct(f.k,A,S)}function g(f){return[(+f[0][0]+ +f[1][0])/2,(+f[0][1]+
+f[1][1])/2]}function M(f,N,w,A){f.on("start.zoom",function(){E(this,arguments).event(A).start()}).on("interrupt.zoom en\
d.zoom",function(){E(this,arguments).event(A).end()}).tween("zoom",function(){var S=this,C=arguments,O=E(S,C).event(A),R=n.
apply(S,C),B=w==null?g(R):typeof w=="function"?w.apply(S,C):w,J=Math.max(R[1][0]-R[0][0],R[1][1]-R[0][1]),q=S.__zoom,G=typeof N==
"function"?N.apply(S,C):N,et=s(q.invert(B).concat(J/q.k),G.invert(B).concat(J/G.k));return function(U){if(U===1)U=G;else{
var rt=et(U),hn=J/rt[2];U=new ct(hn,B[0]-rt[0]*hn,B[1]-rt[1]*hn)}O.zoom(null,U)}})}function E(f,N,w){return!w&&f.__zooming||
new z(f,N)}function z(f,N){this.that=f,this.args=N,this.active=0,this.sourceEvent=null,this.extent=n.apply(f,N),this.taps=
0}z.prototype={event:function(f){return f&&(this.sourceEvent=f),this},start:function(){return++this.active===1&&(this.that.
__zooming=this,this.emit("start")),this},zoom:function(f,N){return this.mouse&&f!=="mouse"&&(this.mouse[1]=N.invert(this.
mouse[0])),this.touch0&&f!=="touch"&&(this.touch0[1]=N.invert(this.touch0[0])),this.touch1&&f!=="touch"&&(this.touch1[1]=
N.invert(this.touch1[0])),this.that.__zoom=N,this.emit("zoom"),this},end:function(){return--this.active===0&&(delete this.
that.__zooming,this.emit("end")),this},emit:function(f){var N=K(this.that).datum();c.call(f,this.that,new gu(f,{sourceEvent:this.
sourceEvent,target:m,transform:this.that.__zoom,dispatch:c}),N)}};function T(f,...N){if(!t.apply(this,arguments))return;
var w=E(this,N).event(f),A=this.__zoom,S=Math.max(o[0],Math.min(o[1],A.k*Math.pow(2,r.apply(this,arguments)))),C=Q(f);if(w.
wheel)(w.mouse[0][0]!==C[0]||w.mouse[0][1]!==C[1])&&(w.mouse[1]=A.invert(w.mouse[0]=C)),clearTimeout(w.wheel);else{if(A.
k===S)return;w.mouse=[C,A.invert(C)],Et(this),w.start()}Xt(f),w.wheel=setTimeout(O,b),w.zoom("mouse",e(k(_(A,S),w.mouse[0],
w.mouse[1]),w.extent,a));function O(){w.wheel=null,w.end()}}function D(f,...N){if(h||!t.apply(this,arguments))return;var w=f.
currentTarget,A=E(this,N,!0).event(f),S=K(f.view).on("mousemove.zoom",B,!0).on("mouseup.zoom",J,!0),C=Q(f,w),O=f.clientX,
R=f.clientY;wn(f.view),Un(f),A.mouse=[C,this.__zoom.invert(C)],Et(this),A.start();function B(q){if(Xt(q),!A.moved){var G=q.
clientX-O,et=q.clientY-R;A.moved=G*G+et*et>v}A.event(q).zoom("mouse",e(k(A.that.__zoom,A.mouse[0]=Q(q,w),A.mouse[1]),A.extent,
a))}function J(q){S.on("mousemove.zoom mouseup.zoom",null),_n(q.view,A.moved),Xt(q),A.event(q).end()}}function $(f,...N){
if(t.apply(this,arguments)){var w=this.__zoom,A=Q(f.changedTouches?f.changedTouches[0]:f,this),S=w.invert(A),C=w.k*(f.shiftKey?
.5:2),O=e(k(_(w,C),A,S),n.apply(this,N),a);Xt(f),u>0?K(this).transition().duration(u).call(M,O,A,f):K(this).call(m.transform,
O,A,f)}}function P(f,...N){if(t.apply(this,arguments)){var w=f.touches,A=w.length,S=E(this,N,f.changedTouches.length===A).
event(f),C,O,R,B;for(Un(f),O=0;O<A;++O)R=w[O],B=Q(R,this),B=[B,this.__zoom.invert(B),R.identifier],S.touch0?!S.touch1&&S.
touch0[2]!==B[2]&&(S.touch1=B,S.taps=0):(S.touch0=B,C=!0,S.taps=1+!!l);l&&(l=clearTimeout(l)),C&&(S.taps<2&&(y=B[0],l=setTimeout(
function(){l=null},p)),Et(this),S.start())}}function x(f,...N){if(this.__zooming){var w=E(this,N).event(f),A=f.changedTouches,
S=A.length,C,O,R,B;for(Xt(f),C=0;C<S;++C)O=A[C],R=Q(O,this),w.touch0&&w.touch0[2]===O.identifier?w.touch0[0]=R:w.touch1&&
w.touch1[2]===O.identifier&&(w.touch1[0]=R);if(O=w.that.__zoom,w.touch1){var J=w.touch0[0],q=w.touch0[1],G=w.touch1[0],et=w.
touch1[1],U=(U=G[0]-J[0])*U+(U=G[1]-J[1])*U,rt=(rt=et[0]-q[0])*rt+(rt=et[1]-q[1])*rt;O=_(O,Math.sqrt(U/rt)),R=[(J[0]+G[0])/
2,(J[1]+G[1])/2],B=[(q[0]+et[0])/2,(q[1]+et[1])/2]}else if(w.touch0)R=w.touch0[0],B=w.touch0[1];else return;w.zoom("touc\
h",e(k(O,R,B),w.extent,a))}}function I(f,...N){if(this.__zooming){var w=E(this,N).event(f),A=f.changedTouches,S=A.length,
C,O;for(Un(f),h&&clearTimeout(h),h=setTimeout(function(){h=null},p),C=0;C<S;++C)O=A[C],w.touch0&&w.touch0[2]===O.identifier?
delete w.touch0:w.touch1&&w.touch1[2]===O.identifier&&delete w.touch1;if(w.touch1&&!w.touch0&&(w.touch0=w.touch1,delete w.
touch1),w.touch0)w.touch0[1]=this.__zoom.invert(w.touch0[0]);else if(w.end(),w.taps===2&&(O=Q(O,this),Math.hypot(y[0]-O[0],
y[1]-O[1])<d)){var R=K(this).on("dblclick.zoom");R&&R.apply(this,arguments)}}}return m.wheelDelta=function(f){return arguments.
length?(r=typeof f=="function"?f:fn(+f),m):r},m.filter=function(f){return arguments.length?(t=typeof f=="function"?f:fn(
!!f),m):t},m.touchable=function(f){return arguments.length?(i=typeof f=="function"?f:fn(!!f),m):i},m.extent=function(f){
return arguments.length?(n=typeof f=="function"?f:fn([[+f[0][0],+f[0][1]],[+f[1][0],+f[1][1]]]),m):n},m.scaleExtent=function(f){
return arguments.length?(o[0]=+f[0],o[1]=+f[1],m):[o[0],o[1]]},m.translateExtent=function(f){return arguments.length?(a[0][0]=
+f[0][0],a[1][0]=+f[1][0],a[0][1]=+f[0][1],a[1][1]=+f[1][1],m):[[a[0][0],a[0][1]],[a[1][0],a[1][1]]]},m.constrain=function(f){
return arguments.length?(e=f,m):e},m.duration=function(f){return arguments.length?(u=+f,m):u},m.interpolate=function(f){
return arguments.length?(s=f,m):s},m.on=function(){var f=c.on.apply(c,arguments);return f===c?m:f},m.clickDistance=function(f){
return arguments.length?(v=(f=+f)*f,m):Math.sqrt(v)},m.tapDistance=function(f){return arguments.length?(d=+f,m):d},m}function _u({parentElement:t,data:n,setTriggerValue:e}){let r=t.querySelector(".network"),i=JSON.stringify([n.seed,n.nodes,
n.links]);if(r.graph?.signature===i){r.graph.inspect(n.focus);return}r.graph?.stop(),r.replaceChildren();let o=K(r),a=o.
append("div").attr("class","tools"),u=o.append("div").attr("class","info").attr("aria-live","polite"),s=o.append("svg").
attr("viewBox","0 0 900 540").attr("role","group").attr("aria-label","Directed citation network").style("width","100%"),
c=s.append("g"),l=gr().scaleExtent([.03,12]).on("zoom",x=>c.attr("transform",x.transform));s.call(l).on("dblclick.zoom",
null);let y=n.nodes.map(x=>({...x,r:x.id===n.seed?16:6+Math.min(7,Math.sqrt(x.degree))})),h=n.links.map(x=>({...x})),p=new Map(
y.map(x=>[x.id,x])),b=!1,v=y.length<=24,d=n.focus,m=cr(y).force("links",sr(h).id(x=>x.id).distance(112)).force("charge",
lr().strength(-320)).force("avoid",ur(x=>x.r+15)).force("x",fr(450).strength(.07)).force("y",hr(270).strength(.1)),_=p.get(
n.seed);_.fx=450,_.fy=270;let k=c.append("g").selectAll("path").data(h).join("path").attr("fill","#73929b").attr("stroke",
"#73929b").attr("stroke-width",1.4);k.append("title").text(x=>x.categories.join(", "));let g=c.append("g").selectAll("g").
data(y).join("g").attr("tabindex",0).attr("role","button").attr("aria-label",x=>x.id).style("cursor","pointer");g.append(
"circle").attr("r",x=>x.r).attr("fill",x=>x===_?"#16344c":x.local?"#08776e":"#b66b21"),g.append("text").attr("y",x=>x.r+
15).attr("text-anchor","middle").attr("stroke","white").attr("stroke-width",4).attr("paint-order","stroke").attr("fill",
"#16344c").attr("font-size",13).text(x=>x.id);let M=x=>u.text(x.id+"  \xB7  "+(x.title||"Outside snapshot")+"  \xB7  "+x.
degree+(x.degree===1?" visible link":" visible links"));function E(x){d=x;let I=new Set([x]);k.attr("opacity",f=>f.source.
id!==x&&f.target.id!==x?.2:(I.add(f.source.id),I.add(f.target.id),1)),g.attr("opacity",f=>I.has(f.id)?1:.58),g.select("c\
ircle").attr("stroke",f=>f.id===x?"#f3b342":"white").attr("stroke-width",3),g.select("text").attr("display",f=>v||f===_||
f.id===x?null:"none"),M(p.get(x))}function z(){g.attr("transform",x=>"translate("+x.x+","+x.y+")"),g.select("text").attr(
"text-anchor",x=>x===_?"middle":x.x<_.x?"end":"start").attr("x",x=>x===_?0:(x.x<_.x?-1:1)*(x.r+6)).attr("y",x=>x===_?x.r+
15:Math.abs(x.x-_.x)<55?x.y<_.y?-16:23:5),k.attr("d",({source:x,target:I})=>"M0,0H"+Math.max(1,Math.hypot(I.x-x.x,I.y-x.
y)-I.r-3)+"m0,0l-7,-3v6z").attr("transform",({source:x,target:I})=>"translate("+x.x+","+x.y+")rotate("+Math.atan2(I.y-x.
y,I.x-x.x)*180/Math.PI+")")}function T(){let x=c.node().getBBox(),I=Math.min(1.6,850/Math.max(1,x.width),490/Math.max(1,
x.height));s.call(l.transform,qt.translate(450,270).scale(I).translate(-x.x-x.width/2,-x.y-x.height/2))}function D(x,I){
return a.append("button").text(x).on("click",I)}D("Fit to screen",T),D("Reset view",()=>{for(let x of y)x.fx=null,x.fy=null;
_.fx=450,_.fy=270,m.alpha(1).tick(100),z(),E(n.seed),T(),b||m.restart()});let $=D("Freeze layout",()=>{b=!b,b?m.stop():m.
alpha(.35).restart(),$.text(b?"Resume layout":"Freeze layout")}),P=D(v?"Hide labels":"Show labels",()=>{v=!v,E(d),P.text(
v?"Hide labels":"Show labels"),T()});g.on("mouseenter",(x,I)=>M(I)).on("mouseleave",()=>M(p.get(d))).on("click",(x,I)=>E(
I.id)).on("dblclick",(x,I)=>{x.stopPropagation(),I.local&&e("open",I.id)}).on("keydown",(x,I)=>{x.key==="Enter"&&E(I.id)}).
call(ue().on("start",()=>{b||m.alphaTarget(.2).restart()}).on("drag",(x,I)=>{I.fx=I.x=x.x,I.fy=I.y=x.y,z()}).on("end",()=>m.
alphaTarget(0))),m.on("tick",z).tick(100),z(),E(d),T(),r.graph={signature:i,inspect:E,stop:()=>m.stop()}}export{_u as default};
