import test from 'node:test';
import assert from 'node:assert/strict';
import { finder, slips, otherKeys } from '../src/lib/find.ts';

const items = [
  ['Lady with the Little Dog', 'Дама с собачкой', 'Anton Chekhov Антон Чехов'],
  ['War and Peace', 'Война и мир', 'Leo Tolstoy Лев Толстой'],
  ['Crime and Punishment', 'Преступление и наказание', 'Fyodor Dostoevsky Фёдор Достоевский'],
  ['Swan Lake', 'Лебединое озеро', 'Pyotr Tchaikovsky Пётр Чайковский'],
  ['The Nose', 'Нос', 'Nikolai Gogol Николай Гоголь'],
];
const find = finder(items, (x) => x);
const first = (q: string) => find(q)[0]?.[0];

test('finds by title and author in either language', () => {
  assert.equal(first('chekhov'), 'Lady with the Little Dog');
  assert.equal(first('Чехов'), 'Lady with the Little Dog');
  assert.equal(first('peace war'), 'War and Peace');
  assert.equal(first('фёдор'), 'Crime and Punishment');
  assert.equal(first('федор'), 'Crime and Punishment');
});
test('forgives spelling mistakes', () => {
  for (const q of ['chekov', 'chehkov', 'чехаф собачка'.split(' ')[1]]) assert.equal(first(q), 'Lady with the Little Dog', q);
  for (const q of ['tolstoi', 'tolstoj', 'талстой']) assert.equal(first(q), 'War and Peace', q);
  for (const q of ['dostoyevsky', 'dostoevski', 'достаевский', 'преступленее']) assert.equal(first(q), 'Crime and Punishment', q);
  for (const q of ['chaikovsky', 'tchaikovski', 'чайковскй']) assert.equal(first(q), 'Swan Lake', q);
});
test('understands the other keyboard layout', () => {
  assert.equal(otherKeys('xt[jd'), 'чехов');
  assert.equal(first('xt[jd'), 'Lady with the Little Dog');
  assert.equal(first('срулрщм'), 'Lady with the Little Dog');
});
test('does not find what is not there', () => {
  assert.deepEqual(find('shakespeare'), []);
  assert.deepEqual(find(''), []);
  assert.deepEqual(find('war zzzz'), []);
});
test('short words are not guessed', () => {
  assert.equal(first('нос'), 'The Nose');
  assert.deepEqual(find('лос'), []);
});
test('slips counts a swap as one', () => assert.equal(slips('abcd', 'acbd', 2), 1));
