/* dc-lite: a tiny runtime for Jenseits page templates.
   Templates use {{ path }} holes, <sc-for list as>, <sc-if value>, <dc-import name>,
   on<Event>="{{ handler }}" and ref="{{ fn }}". Logic is a class extending DCLogic. */
(function () {
  'use strict';
  const HOLE = /\{\{\s*([^}]*?)\s*\}\}/g;
  const ONLY = /^\{\{\s*([^}]*?)\s*\}\}$/;
  const EVT = { onChange: 'input', onInput: 'input', onClick: 'click', onSubmit: 'submit', onPointerMove: 'pointermove', onPointerLeave: 'pointerleave', onPointerEnter: 'pointerenter', onPointerOver: 'pointerover', onPointerDown: 'pointerdown', onPointerUp: 'pointerup', onKeyDown: 'keydown', onFocus: 'focusin', onBlur: 'focusout', onMouseEnter: 'mouseenter', onMouseLeave: 'mouseleave' };
  const DEFS = {};
  const queue = new Set();
  let flushing = false;

  class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(u) {
      const patch = typeof u === 'function' ? u(this.state, this.props) : u;
      if (!patch) return;
      if (!this.__prev) this.__prev = Object.assign({}, this.state);
      this.state = Object.assign({}, this.state, patch);
      if (this.__view) { queue.add(this.__view); schedule(); }
    }
    renderVals() { return {}; }
  }
  window.DCLogic = DCLogic;

  function schedule() {
    if (flushing) return;
    flushing = true;
    queueMicrotask(() => {
      flushing = false;
      const views = Array.from(queue); queue.clear();
      views.forEach((v) => v.alive && v.update());
    });
  }

  function lookup(expr, scopes) {
    if (expr === 'true') return true;
    if (expr === 'false') return false;
    if (expr === 'null') return null;
    if (/^-?\d+(\.\d+)?$/.test(expr)) return Number(expr);
    if (/^(['"]).*\1$/.test(expr)) return expr.slice(1, -1);
    const parts = expr.split('.');
    for (let i = scopes.length - 1; i >= 0; i--) {
      const s = scopes[i];
      if (s && Object.prototype.hasOwnProperty.call(s, parts[0])) {
        let v = s[parts[0]];
        for (let k = 1; k < parts.length && v != null; k++) v = v[parts[k]];
        return v;
      }
    }
    return undefined;
  }
  const str = (v) => (v == null || v === false ? '' : String(v));
  const interp = (tpl, scopes) => tpl.replace(HOLE, (_, e) => str(lookup(e, scopes)));

  /* ---------- compile a DOM fragment into bindings ---------- */
  function compile(root, owner) {
    const binds = [];
    const walk = (node) => {
      let child = node.firstChild;
      while (child) {
        const next = child.nextSibling;
        if (child.nodeType === 3) {
          if (child.data.indexOf('{{') >= 0) { const t = child.data; binds.push({ k: 'text', n: child, t }); }
        } else if (child.nodeType === 1) {
          const tag = child.tagName.toLowerCase();
          if (tag === 'sc-for' || tag === 'sc-if') {
            const anchor = document.createComment(tag);
            const tpl = child.ownerDocument.createDocumentFragment(); // stays inert: no fetches for unresolved src holes
            while (child.firstChild) tpl.appendChild(child.firstChild);
            if (tag === 'sc-for') binds.push({ k: 'for', a: anchor, tpl, list: (child.getAttribute('list') || '').replace(ONLY, '$1'), as: child.getAttribute('as') || 'item', items: [] });
            else binds.push({ k: 'if', a: anchor, tpl, val: (child.getAttribute('value') || '').replace(ONLY, '$1'), inst: null });
            node.replaceChild(anchor, child);
          } else if (tag === 'dc-import') {
            const host = document.createElement('div');
            host.style.display = 'contents';
            const props = [];
            for (const at of Array.from(child.attributes)) {
              if (at.name === 'name' || at.name.startsWith('hint-')) continue;
              props.push([camel(at.name), at.value]);
            }
            binds.push({ k: 'import', host, name: child.getAttribute('name'), props, view: null });
            node.replaceChild(host, child);
          } else {
            for (const at of Array.from(child.attributes)) {
              const v = at.value;
              if (v.indexOf('{{') < 0) continue;
              const m = v.match(ONLY);
              if (/^on[A-Z]/.test(at.name) || /^on[a-z]+$/.test(at.name) && m) {
                const key = Object.keys(EVT).find((k) => k.toLowerCase() === at.name.toLowerCase()) || at.name;
                const b = { k: 'evt', n: child, e: m ? m[1] : '', fn: null };
                child.removeAttribute(at.name);
                child.addEventListener(EVT[key] || key.slice(2).toLowerCase(), (ev) => { if (typeof b.fn === 'function') b.fn(ev); });
                binds.push(b);
              } else if (at.name === 'ref') {
                child.removeAttribute('ref');
                binds.push({ k: 'ref', n: child, e: m ? m[1] : '', done: false });
              } else {
                binds.push({ k: 'attr', n: child, name: at.name, t: v, whole: m ? m[1] : null });
                child.removeAttribute(at.name);
              }
            }
            walk(child);
          }
        }
        child = next;
      }
    };
    walk(root);
    return binds;
  }
  const camel = (s) => s.replace(/-([a-z])/g, (_, c) => c.toUpperCase());

  function apply(binds, scopes, owner, mounts) {
    for (const b of binds) {
      if (b.k === 'text') { const v = interp(b.t, scopes); if (b.n.data !== v) b.n.data = v; }
      else if (b.k === 'attr') {
        const raw = b.whole != null ? lookup(b.whole, scopes) : null;
        if (b.name === 'value' && 'value' in b.n) { const v = b.whole != null ? str(raw) : interp(b.t, scopes); if (b.n.value !== v) b.n.value = v; continue; }
        if (b.whole != null && (raw === false || raw == null)) { b.n.removeAttribute(b.name); continue; }
        const v = b.whole != null ? String(raw) : interp(b.t, scopes);
        if (b.n.getAttribute(b.name) !== v) b.n.setAttribute(b.name, v);
      } else if (b.k === 'evt') b.fn = lookup(b.e, scopes);
      else if (b.k === 'ref') { if (!b.done) { const f = lookup(b.e, scopes); if (typeof f === 'function') { b.done = true; mounts.push(() => f(b.n)); } } }
      else if (b.k === 'for') updateFor(b, scopes, owner, mounts);
      else if (b.k === 'if') updateIf(b, scopes, owner, mounts);
      else if (b.k === 'import') updateImport(b, scopes, mounts);
    }
  }

  function makeInst(tpl, scopes, owner, mounts) {
    const frag = tpl.cloneNode(true);
    const binds = compile(frag, owner);
    const nodes = Array.from(frag.childNodes);
    apply(binds, scopes, owner, mounts);
    return { frag, nodes, binds };
  }
  function destroy(inst) {
    inst.binds.forEach(function kill(b) {
      if (b.k === 'import' && b.view) b.view.unmount();
      if (b.k === 'for') b.items.forEach(destroy);
      if (b.k === 'if' && b.inst) destroy(b.inst);
    });
    inst.nodes.forEach((n) => n.parentNode && n.parentNode.removeChild(n));
  }
  function updateFor(b, scopes, owner, mounts) {
    const list = lookup(b.list, scopes) || [];
    const parent = b.a.parentNode;
    for (let i = 0; i < list.length; i++) {
      const sc = scopes.concat([{ [b.as]: list[i] }]);
      if (b.items[i]) { b.items[i].scopes = sc; apply(b.items[i].binds, sc, owner, mounts); }
      else {
        const inst = makeInst(b.tpl, sc, owner, mounts);
        const ref = i > 0 ? b.items[i - 1].nodes[b.items[i - 1].nodes.length - 1].nextSibling : b.a.nextSibling;
        parent.insertBefore(inst.frag, i > 0 ? ref : b.a.nextSibling);
        b.items[i] = inst;
      }
    }
    while (b.items.length > list.length) destroy(b.items.pop());
  }
  function updateIf(b, scopes, owner, mounts) {
    const on = !!lookup(b.val, scopes);
    if (on && !b.inst) { b.inst = makeInst(b.tpl, scopes, owner, mounts); b.a.parentNode.insertBefore(b.inst.frag, b.a.nextSibling); }
    else if (on) apply(b.inst.binds, scopes, owner, mounts);
    else if (b.inst) { destroy(b.inst); b.inst = null; }
  }
  function updateImport(b, scopes, mounts) {
    const props = {};
    for (const [k, v] of b.props) { const m = v.match(ONLY); props[k] = m ? lookup(m[1], scopes) : (v.indexOf('{{') >= 0 ? interp(v, scopes) : v); }
    if (!b.view) { b.view = new View(b.name, props); b.view.mountInto(b.host, mounts); }
    else b.view.setProps(props);
  }

  /* ---------- a component instance ---------- */
  class View {
    constructor(name, props) {
      const d = DEFS[name];
      if (!d) throw new Error('dc-lite: unknown component ' + name);
      this.def = d;
      const full = Object.assign({}, d.defaults, props);
      this.logic = new d.Logic(full);
      this.logic.props = full;
      this.logic.__view = this;
      this.alive = true;
    }
    mountInto(host, mounts) {
      const frag = this.def.tpl.content.cloneNode(true);
      this.binds = compile(frag, this);
      const own = [];
      apply(this.binds, [this.logic.renderVals() || {}], this, own);
      host.appendChild(frag);
      own.forEach((f) => f());
      const did = () => { if (this.logic.componentDidMount) this.logic.componentDidMount(); };
      if (mounts) mounts.push(did); else did();
      this.logic.__prev = null;
    }
    setProps(p) {
      const next = Object.assign({}, this.def.defaults, p);
      const changed = Object.keys(next).some((k) => next[k] !== this.logic.props[k]);
      if (!changed) return;
      this.__prevProps = this.logic.props;
      this.logic.props = next;
      this.update();
    }
    update() {
      if (!this.alive) return;
      const prevState = this.logic.__prev || this.logic.state, prevProps = this.__prevProps || this.logic.props;
      this.logic.__prev = null; this.__prevProps = null;
      const mounts = [];
      apply(this.binds, [this.logic.renderVals() || {}], this, mounts);
      mounts.forEach((f) => f());
      if (this.logic.componentDidUpdate) this.logic.componentDidUpdate(prevProps, prevState);
    }
    unmount() {
      this.alive = false;
      if (this.logic.componentWillUnmount) this.logic.componentWillUnmount();
      this.binds.forEach(function kill(b) {
        if (b.k === 'import' && b.view) b.view.unmount();
        if (b.k === 'for') b.items.forEach(destroy);
        if (b.k === 'if' && b.inst) destroy(b.inst);
      });
    }
  }

  /* ---------- registration + boot ---------- */
  const headSeen = new Set();
  function define(name, tplEl, code, defaults) {
    // hoist <helmet> contents into <head>
    const helmet = tplEl.content.querySelector('helmet');
    if (helmet) {
      Array.from(helmet.children).forEach((el) => {
        const key = el.outerHTML;
        if (headSeen.has(key)) return; headSeen.add(key);
        const tag = el.tagName.toLowerCase();
        if (tag === 'style' && /^\s*body\{margin:0\}\s*$/.test(el.textContent)) return;
        document.head.appendChild(el.cloneNode(true));
      });
      helmet.remove();
    }
    const Logic = new Function('DCLogic', code + '\n;return Component;')(DCLogic);
    DEFS[name] = { tpl: tplEl, Logic, defaults: defaults || {} };
  }
  function boot() {
    document.querySelectorAll('template[data-dc]').forEach((t) => {
      const name = t.getAttribute('data-dc');
      const s = document.querySelector('script[type="text/x-dc"][data-for="' + name + '"]');
      let defaults = {};
      try {
        const p = JSON.parse(s.getAttribute('data-props') || '{}');
        for (const k in p) if (k[0] !== '$' && p[k] && 'default' in p[k]) defaults[k] = p[k].default;
      } catch (e) { /* no props */ }
      define(name, t, s.textContent, defaults);
    });
    const root = document.querySelector('[data-dc-root]');
    const v = new View(root.getAttribute('data-dc-root'), {});
    v.mountInto(root, null);
    document.documentElement.classList.add('dc-ready');
    if (location.hash) { const el = document.getElementById(location.hash.slice(1)); if (el) requestAnimationFrame(() => el.scrollIntoView()); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
