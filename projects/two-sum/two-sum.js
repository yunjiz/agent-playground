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

module.exports = { twoSum };
