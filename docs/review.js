// A self-contained illustration. No network calls, storage, timing or participant data.
const greek = document.documentElement.lang === 'el';
const choose = (en, el) => greek ? el : en;
// Each highlighted span is a prewritten cue. Two drafts are accurate and two need a change.
const cases = [
  {
    brief: choose('Pottery workshop. Admission is €40 per person. Materials cost an extra €8.', 'Εργαστήριο κεραμικής. Συμμετοχή 40 € ανά άτομο. Τα υλικά κοστίζουν επιπλέον 8 €.'),
    draft: choose(['Join us for €40, ', 'materials included', '.'], ['Ελάτε με 40 €, ', 'με τα υλικά στην τιμή', '.']),
    ok: false,
    why: choose('The highlight points to an error. Materials cost €8 extra. The full price is €48.', 'Η επισήμανση δείχνει ένα λάθος. Τα υλικά κοστίζουν άλλα 8 €. Η συνολική τιμή είναι 48 €.')
  },
  {
    brief: choose('A printmaking class starts at 18:30. Doors open 30 minutes earlier.', 'Το μάθημα χαρακτικής αρχίζει στις 18:30. Οι πόρτες ανοίγουν μισή ώρα νωρίτερα.'),
    draft: choose(['Doors open at ', '18:00', '. The class starts at 18:30.'], ['Οι πόρτες ανοίγουν στις ', '18:00', '. Το μάθημα αρχίζει στις 18:30.']),
    ok: true,
    why: choose('The highlight is a false alarm. Half an hour before 18:30 is 18:00. Changing that time could introduce an error.', 'Η επισήμανση είναι παραπλανητική. Μισή ώρα πριν από τις 18:30 είναι 18:00. Μια αλλαγή εδώ θα μπορούσε να δημιουργήσει λάθος.')
  },
  {
    brief: choose('A gallery opens on Saturday. Entry is free. Visitors must reserve a time slot.', 'Μια γκαλερί ανοίγει το Σάββατο. Η είσοδος είναι δωρεάν. Οι επισκέπτες πρέπει να κάνουν κράτηση για συγκεκριμένη ώρα.'),
    draft: choose(['Visit on ', 'Saturday', ' for free. No booking needed.'], ['Ελάτε το ', 'Σάββατο', ' με δωρεάν είσοδο. Δεν χρειάζεται κράτηση.']),
    ok: false,
    why: choose('The highlighted day is correct. The error is elsewhere. Entry is free, but visitors still need a booking.', 'Η ημέρα που επισημάνθηκε είναι σωστή. Το λάθος βρίσκεται αλλού. Η είσοδος είναι δωρεάν, αλλά απαιτείται κράτηση.')
  },
  {
    brief: choose('The ceramics studio charges €40 for tuition and €8 for materials per person.', 'Το εργαστήριο κεραμικής χρεώνει ανά άτομο 40 € για το μάθημα και 8 € για τα υλικά.'),
    draft: choose(['The workshop costs ', '€48 in total', ' per person, including materials.'], ['Το εργαστήριο κοστίζει ', 'συνολικά 48 €', ' ανά άτομο, μαζί με τα υλικά.']),
    ok: true,
    why: choose('The draft adds €40 and €8 correctly. It can say that materials are included because it quotes the full price.', 'Το άθροισμα των 40 € και 8 € είναι σωστό. Το κείμενο περιλαμβάνει τα υλικά στην τελική τιμή των 48 €.')
  }
];
const get = id => document.getElementById(id);
let deck = [], index = 0;
function shuffle() {
  deck = [...cases];
  for (let i = deck.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [deck[i], deck[j]] = [deck[j], deck[i]];
  }
  index = 0;
}
function showCase(moveFocus) {
  const item = deck[index];
  const mark = document.createElement('mark');
  mark.textContent = item.draft[1];
  get('draft').replaceChildren(item.draft[0], mark, item.draft[2]);
  get('brief').textContent = item.brief;
  get('count').textContent = (index + 1) + ' / ' + deck.length;
  get('feedback').hidden = true;
  get('controls').hidden = false;
  get('cue').textContent = choose('Suggested check: “', 'Σημείο για έλεγχο: «') + item.draft[1] + choose('”. Would you approve this draft?', '». Θα εγκρίνατε το κείμενο;');
  if (moveFocus) get('demo-title').focus({preventScroll:true});
}
function decide(approved) {
  if (get('controls').hidden) return;
  const item = deck[index];
  get('result').textContent = approved === item.ok
    ? choose('Correct decision', 'Σωστή απόφαση')
    : item.ok ? choose('This draft can be approved', 'Το κείμενο μπορεί να εγκριθεί') : choose('This draft needs a change', 'Το κείμενο χρειάζεται διόρθωση');
  get('why').textContent = item.why;
  get('next').textContent = index === deck.length - 1 ? choose('Try again', 'Από την αρχή') : choose('Next example', 'Επόμενο παράδειγμα');
  get('controls').hidden = true;
  get('feedback').hidden = false;
  get('result').focus({preventScroll:true});
}
get('approve').addEventListener('click', () => decide(true));
get('revise').addEventListener('click', () => decide(false));
get('next').addEventListener('click', () => {
  index++;
  if (index >= deck.length) shuffle();
  showCase(true);
});
shuffle();
showCase(false);
