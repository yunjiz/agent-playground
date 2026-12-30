'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const { threeSum } = require('../two-sum');

// --- Happy path -------------------------------------------------------------

test('finds the unique triplets in the classic example', () => {
  assert.deepEqual(threeSum([-1, 0, 1, 2, -1, -4], 0), [
    [-1, -1, 2],
    [-1, 0, 1],
  ]);
});

test('sorts each triplet ascending regardless of input order', () => {
  assert.deepEqual(threeSum([0, -1, 1], 0), [[-1, 0, 1]]);
  assert.deepEqual(threeSum([5, 1, 4], 10), [[1, 4, 5]]);
});

test('works with a non-zero target', () => {
  assert.deepEqual(threeSum([1, 2, 3, 4, 5], 10), [
    [1, 4, 5],
    [2, 3, 5],
  ]);
});

test('works with negative numbers', () => {
  assert.deepEqual(threeSum([-5, -4, -3, -2, -1], -8), [
    [-5, -2, -1],
    [-4, -3, -1],
  ]);
});

test('works with fractional numbers', () => {
  assert.deepEqual(threeSum([1.5, 2.5, 3], 7), [[1.5, 2.5, 3]]);
});

// --- Duplicates: the "reused element" and "duplicate result" mistakes ------

test('deduplicates triplets that repeat after sorting', () => {
  // mistake to avoid: [[-2,0,2],[-2,0,2]] (two 0s, two 2s)
  assert.deepEqual(threeSum([-2, 0, 0, 2, 2], 0), [[-2, 0, 2]]);
});

test('returns only one triplet for all-identical elements', () => {
  // mistake to avoid: [[0,0,0],[0,0,0]]
  assert.deepEqual(threeSum([0, 0, 0, 0], 0), [[0, 0, 0]]);
});

test('counts a repeated triplet once even with many copies', () => {
  assert.deepEqual(threeSum([-1, -1, 0, 1, 1], 0), [[-1, 0, 1]]);
});

// --- No solution ------------------------------------------------------------

test('returns an empty array when no triplet adds up', () => {
  assert.deepEqual(threeSum([1, 2, 3], 100), []);
  assert.deepEqual(threeSum([0, 1, 2], 5), []);
});

// --- Invalid input: mistakes and misuse ------------------------------------

test('rejects a non-array nums', () => {
  assert.throws(() => threeSum('abc', 0), TypeError);
  assert.throws(() => threeSum({ 0: 1, 1: 2, 2: 3 }, 6), TypeError);
  assert.throws(() => threeSum(null, 0), TypeError);
  assert.throws(() => threeSum(undefined, 0), TypeError);
});

test('rejects arrays with fewer than three elements', () => {
  assert.throws(() => threeSum([], 0), /at least three elements/);
  assert.throws(() => threeSum([1], 1), /at least three elements/);
  assert.throws(() => threeSum([1, 2], 3), /at least three elements/);
});

test('rejects non-numeric or non-finite elements', () => {
  assert.throws(() => threeSum([1, '2', 3], 6), TypeError);
  assert.throws(() => threeSum([1, null, 3], 6), TypeError);
  assert.throws(() => threeSum([1, NaN, 3], 6), TypeError);
  assert.throws(() => threeSum([1, 2, Infinity], 6), TypeError);
});

test('rejects a non-numeric or non-finite target', () => {
  assert.throws(() => threeSum([1, 2, 3], '6'), TypeError);
  assert.throws(() => threeSum([1, 2, 3], null), TypeError);
  assert.throws(() => threeSum([1, 2, 3], NaN), TypeError);
  assert.throws(() => threeSum([1, 2, 3], Infinity), TypeError);
});

// --- Purity -----------------------------------------------------------------

test('does not mutate or reorder the input array', () => {
  const nums = [3, -1, 0, 1, 2];
  threeSum(nums, 0);
  assert.deepEqual(nums, [3, -1, 0, 1, 2]);
});
