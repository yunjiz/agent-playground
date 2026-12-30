'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const { twoSum } = require('../two-sum');

// --- Happy path -------------------------------------------------------------

test('finds the pair in the classic example', () => {
  assert.deepEqual(twoSum([2, 7, 11, 15], 9), [0, 1]);
});

test('finds a pair that is not the first two elements', () => {
  assert.deepEqual(twoSum([3, 2, 4], 6), [1, 2]);
  assert.deepEqual(twoSum([1, 2, 4, 8], 12), [2, 3]);
});

test('returns the pair at the very end of the array', () => {
  assert.deepEqual(twoSum([1, 3, 5, 9], 14), [2, 3]);
});

// --- Duplicates: the "same element twice" mistake --------------------------

test('does not reuse the same element for duplicates', () => {
  // [3, 3] with target 6: an index must never equal itself.
  assert.deepEqual(twoSum([3, 3], 6), [0, 1]);
});

test('finds the first matching pair when several duplicates exist', () => {
  assert.deepEqual(twoSum([2, 5, 5, 5], 7), [0, 1]);
  assert.deepEqual(twoSum([0, 0, 0], 0), [0, 1]);
});

// --- Numeric edge cases -----------------------------------------------------

test('handles negative numbers', () => {
  assert.deepEqual(twoSum([-1, -2, -3, -4, -5], -8), [2, 4]);
});

test('handles mixed signs', () => {
  assert.deepEqual(twoSum([-3, 4, 3, 90], 0), [0, 2]);
  assert.deepEqual(twoSum([-1, 2, 1], 0), [0, 2]); // -1 + 1 = 0, not -1 + 2
});

test('handles zeros', () => {
  assert.deepEqual(twoSum([0, 4, 3, 0], 0), [0, 3]);
});

test('handles fractional numbers', () => {
  assert.deepEqual(twoSum([1.5, 2.5, 7], 4), [0, 1]);
});

// --- No solution ------------------------------------------------------------

test('returns null when no pair sums to the target', () => {
  assert.equal(twoSum([1, 2, 3], 100), null);
  assert.equal(twoSum([1, 1, 1], 5), null);
});

// --- Invalid input: mistakes and misuse ------------------------------------

test('rejects a non-array nums', () => {
  assert.throws(() => twoSum('2,7', 9), TypeError);
  assert.throws(() => twoSum({ 0: 2, 1: 7 }, 9), TypeError);
  assert.throws(() => twoSum(null, 9), TypeError);
  assert.throws(() => twoSum(undefined, 9), TypeError);
});

test('rejects arrays with fewer than two elements', () => {
  assert.throws(() => twoSum([], 0), /at least two elements/);
  assert.throws(() => twoSum([5], 5), /at least two elements/);
});

test('rejects non-numeric or non-finite elements', () => {
  assert.throws(() => twoSum([2, '7'], 9), TypeError);
  assert.throws(() => twoSum([2, null], 9), TypeError);
  assert.throws(() => twoSum([2, NaN], 9), TypeError);
  assert.throws(() => twoSum([2, Infinity], 9), TypeError);
});

test('rejects a non-numeric or non-finite target', () => {
  assert.throws(() => twoSum([1, 2], '3'), TypeError);
  assert.throws(() => twoSum([1, 2], null), TypeError);
  assert.throws(() => twoSum([1, 2], NaN), TypeError);
  assert.throws(() => twoSum([1, 2], Infinity), TypeError);
});

// --- Purity -----------------------------------------------------------------

test('does not mutate the input array', () => {
  const nums = [2, 7, 11, 15];
  twoSum(nums, 9);
  assert.deepEqual(nums, [2, 7, 11, 15]);
});
