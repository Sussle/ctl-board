// Small template renderer for the broker prototype. Turns the <template id="view"> markup
// on each page into React elements. Supports {{ value }}, <sc-for>, <sc-if> and data-for rows.
const DCLogic = React.Component;
(() => {
  const NAMES = { class: 'className', for: 'htmlFor', onclick: 'onClick', onchange: 'onChange', onblur: 'onBlur', autocomplete: 'autoComplete', inputmode: 'inputMode' };
  const look = (path, scope) => path === 'true' ? true : path === 'false' ? false : path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), scope);
  const fill = (text, scope) => {
    const whole = /^\{\{\s*([^}]+?)\s*\}\}$/.exec(text);
    return whole ? look(whole[1], scope) : text.replace(/\{\{\s*([^}]+?)\s*\}\}/g, (m, p) => look(p, scope) ?? '');
  };
  const css = (text) => Object.fromEntries(text.split(';').filter((r) => r.trim()).map((r) => {
    const i = r.indexOf(':');
    return [r.slice(0, i).trim().replace(/-([a-z])/g, (m, c) => c.toUpperCase()), r.slice(i + 1).trim()];
  }));
  const kids = (node, scope) => [...node.childNodes].map((n, i) => draw(n, scope, i));
  const loop = (list, as, scope, each) => (look(list, scope) || []).map((item, i) => each({ ...scope, [as]: item, $index: i }, i));
  const draw = (n, scope, key) => {
    if (n.nodeType === 3) return n.data.trim() ? fill(n.data, scope) : (n.data && !n.data.includes('\n') ? ' ' : null);
    if (n.nodeType !== 1) return null;
    const tag = n.localName, h = React.createElement;
    if (tag === 'sc-if') return fill(n.getAttribute('value'), scope) ? h(React.Fragment, { key }, ...kids(n, scope)) : null;
    if (tag === 'sc-for') return loop(n.getAttribute('list').replace(/[{}\s]/g, ''), n.getAttribute('as'), scope, (s, i) => h(React.Fragment, { key: key + '-' + i }, ...kids(n, s)));
    const make = (s, k) => {
      const props = { key: k };
      for (const a of n.attributes) {
        if (a.name === 'data-for' || a.name === 'data-as') continue;
        const v = fill(a.value, s);
        props[NAMES[a.name] || a.name] = a.name === 'style' ? css(v) : v;
      }
      return h(tag, props, ...kids(n, s));
    };
    return n.hasAttribute('data-for') ? loop(n.getAttribute('data-for'), n.getAttribute('data-as'), scope, (s, i) => make(s, key + '-' + i)) : make(scope, key);
  };
  window.mountView = (Page, props) => {
    const view = document.getElementById('view').content;
    Page.prototype.render = function () { return React.createElement(React.Fragment, null, ...kids(view, this.renderVals())); };
    ReactDOM.createRoot(document.getElementById('app')).render(React.createElement(Page, props));
  };
})();
