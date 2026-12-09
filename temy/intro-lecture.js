document.querySelectorAll('[data-demo]').forEach(demo => {
  const controls = demo.querySelector('.intro-controls');
  const panels = [...demo.querySelectorAll('[data-view]')];
  const buttons = panels.map(panel => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = panel.dataset.view;
    button.addEventListener('click', () => select(panel));
    controls.append(button);
    return button;
  });
  function select(activePanel) {
    panels.forEach((panel, index) => {
      const active = panel === activePanel;
      panel.hidden = !active;
      buttons[index].setAttribute('aria-pressed', String(active));
    });
  }
  controls.setAttribute('role', 'group');
  select(panels[0]);
});
