// CSS handles selection. Announce the selected result without moving keyboard focus.
for (const figure of document.querySelectorAll('.lab')) {
  const live = figure.querySelector('.announce')
  figure.addEventListener('change', event => {
    if (!live || !event.target.matches('input[type="radio"]')) return
    const result = [...figure.querySelectorAll('[data-state]')].find(
      item => item.dataset.state === event.target.value && item.hasAttribute('data-summary')
    )
    if (result) live.textContent = result.dataset.summary
  })
}
