(() => {
  const root = document.querySelector('.choose')
  const el = document.documentElement.lang === 'el'
  const output = root.querySelector('output')
  const choices = root.querySelector('.choices')
  const compare = root.querySelector('.switch')
  function refresh() {
    const selection = choices.querySelector(':checked')
    if (!selection) return
    const sentBack = selection.value
    const alternate = compare.querySelector(':checked').value === 'B'
    const missed = ['D3', alternate ? 'D7' : 'D4']
    const through = missed.filter(id => id !== sentBack)
    const headline = document.createElement('b')
    const n = through.length + 1
    headline.textContent = el ? 'Επιστροφή ' + sentBack + ' · ' + n + ' λάθη σε 6 εγκρίσεις'
                              : 'Return ' + sentBack + ' · ' + n + ' errors in 6 approvals'
    const first = el ? (missed.includes(sentBack) ? 'Κράτησες πίσω ένα κείμενο με λάθος. ' : 'Το κείμενο που έστειλες πίσω ήταν σωστό. ')
                     : (missed.includes(sentBack) ? 'You held a draft with an error. ' : 'The draft you held was clean. ')
    const last = el ? 'Έμεινε ένα λάθος στο ' + through.join(' κι ένα στο ') + '. Στο D8 προστέθηκε ένα νέο λάθος.'
                    : 'One miss remained on ' + through.join(' and one on ') + '. D8 had a new error.'
    output.replaceChildren(headline, first + last)
    compare.hidden = false
  }
  choices.hidden = false
  root.addEventListener('change', refresh)
  window.addEventListener('pageshow', refresh)
  refresh()
  const bar = document.querySelector('.pass')
  const url = document.querySelector('link[rel=canonical]').href
  const status = bar.querySelector('[role=status]')
  bar.hidden = false
  bar.querySelector('.copyLink').addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(url)
      status.textContent = el ? 'Αντιγράφηκε ο σύνδεσμος.' : 'Link copied.'
    } catch { status.textContent = url }
  })
  const share = bar.querySelector('.actionAlt')
  if (typeof navigator.share === 'function') {
    share.hidden = false
    share.addEventListener('click', async () => {
      try { await navigator.share({ title: document.querySelector('h1').textContent, url }) }
      catch (err) { if (err.name !== 'AbortError') status.textContent = url }
    })
  }
})()
