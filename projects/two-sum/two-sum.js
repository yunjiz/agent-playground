'use strict';

/**
 * Returns the indices [i, j] (with i < j) of the two distinct elements in
 * `nums` whose sum equals `target`, or null if no such pair exists.
 *
 * Uses a single pass with a hash map, so each number is looked up before it
 * is inserted: the same element is never used twice, even when the array
 * contains duplicates (e.g. [3, 3] with target 6 returns [0, 1]).
 *
 * Throws a TypeError/Error with a clear message for invalid input:
 *  - `nums` is not an array
 *  - `nums` has fewer than two elements
 *  - an element of `nums` is not a finite number
 *  - `target` is not a finite number
 *
 * @param {number[]} nums
 * @param {number} target
 * @returns {[number, number] | null}
 */
function twoSum(nums, target) {
  if (!Array.isArray(nums)) {
    throw new TypeError('nums must be an array');
  }
  if (nums.length < 2) {
    throw new Error('nums must contain at least two elements');
  }
  if (typeof target !== 'number' || !Number.isFinite(target)) {
    throw new TypeError('target must be a finite number');
  }
  for (const n of nums) {
    if (typeof n !== 'number' || !Number.isFinite(n)) {
      throw new TypeError('every element of nums must be a finite number');
    }
  }

  const seen = new Map(); // value -> index
  for (let i = 0; i < nums.length; i++) {
    const complement = target - nums[i];
    if (seen.has(complement)) {
      return [seen.get(complement), i];
    }
    seen.set(nums[i], i);
  }
  return null;
}

/**
 * Returns every unique triplet [a, b, c] (sorted ascending within each
 * triplet) whose elements sum to `target`. Triplets are deduplicated by
 * value, so repeated numbers never produce duplicate results. Returns an
 * empty array when no triplet adds up to `target`.
 *
 * Uses sorting plus two pointers; the input array is never mutated.
 *
 * Throws a TypeError/Error with a clear message for invalid input:
 *  - `nums` is not an array
 *  - `nums` has fewer than three elements
 *  - an element of `nums` is not a finite number
 *  - `target` is not a finite number
 *
 * @param {number[]} nums
 * @param {number} target
 * @returns {[number, number, number][]}
 */
function threeSum(nums, target) {
  if (!Array.isArray(nums)) {
    throw new TypeError('nums must be an array');
  }
  if (nums.length < 3) {
    throw new Error('nums must contain at least three elements');
  }
  if (typeof target !== 'number' || !Number.isFinite(target)) {
    throw new TypeError('target must be a finite number');
  }
  for (const n of nums) {
    if (typeof n !== 'number' || !Number.isFinite(n)) {
      throw new TypeError('every element of nums must be a finite number');
    }
  }

  const sorted = [...nums].sort((a, b) => a - b);
  const result = [];
  for (let i = 0; i <= sorted.length - 3; i++) {
    if (i > 0 && sorted[i] === sorted[i - 1]) continue; // same value, same triplets
    let lo = i + 1;
    let hi = sorted.length - 1;
    const need = target - sorted[i];
    while (lo < hi) {
      const sum = sorted[lo] + sorted[hi];
      if (sum === need) {
        result.push([sorted[i], sorted[lo], sorted[hi]]);
        const left = sorted[lo];
        const right = sorted[hi];
        while (lo < hi && sorted[lo] === left) lo++; // skip duplicate values
        while (lo < hi && sorted[hi] === right) hi--;
      } else if (sum < need) {
        lo++;
      } else {
        hi--;
      }
    }
  }
  return result;
}

module.exports = { twoSum, threeSum };
