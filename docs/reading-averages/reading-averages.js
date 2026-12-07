const slider = document.querySelector('#books');
const plot = document.querySelector('#plot');
const fixedBooks = [1, 2, 4, 5];

// A row has a label, a mark on the shared scale, and an exact value.
function addRow(label, classes) {
  const row = document.createElement('div');
  row.className = 'row ' + classes;
  row.innerHTML = '<span class="label"></span><span class="track" aria-hidden="true"><span class="mark"></span></span><span class="value"></span>';
  row.querySelector('.label').textContent = label;
  plot.append(row);
  return row;
}

function place(row, books) {
  // The axis runs from 0 to 100, so a book count is also a percentage.
  row.style.setProperty('--position', books + '%');
  row.querySelector('.value').textContent = books;
}

const names = ['Ari', 'Bo', 'Kai', 'Lee'];
names.forEach((name, index) => place(addRow(name, 'reader'), fixedBooks[index]));
const samRow = addRow('Sam', 'reader adjustable');
const meanRow = addRow('Mean', 'summary mean');
const medianRow = addRow('Median', 'summary median');
function update() {
  const sam = slider.valueAsNumber;
  const counts = [...fixedBooks, sam];
  const total = counts.reduce((sum, count) => sum + count, 0);
  const mean = total / counts.length;
  const median = counts[2]; // Already sorted: Sam always has at least 8 books.
  place(samRow, sam);
  place(meanRow, mean);
  place(medianRow, median);
  document.querySelector('#stats').textContent = 'Mean ' + mean + ', median ' + median + '.';
  document.querySelector('#reason').textContent =
    'The five readers total ' + total + ' books, so the mean is ' + total + ' ÷ 5 = ' + mean +
    '. In order, their counts are ' + counts.join(', ') + '. The third count is ' + median +
    ', so it is the median. Adding five books to Sam’s count raises the mean by one book and leaves the middle reader in place.';
}

slider.addEventListener('input', update);
document.querySelector('#reset').addEventListener('click', () => {
  slider.value = 8;
  update();
  slider.focus();
});
update();
