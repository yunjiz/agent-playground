# two-sum

Finds pairs and triplets of numbers in an array that add up to a target
value — the classic "two sum" and "three sum" problems.

## `twoSum(nums, target)`

Returns the indices `[i, j]` of the two distinct elements whose sum equals
`target`, or `null` when no pair adds up to `target`. Invalid input (a
non-array, fewer than two elements, non-numeric entries, or a non-finite
`target`) throws with a clear message.

Uses a single pass with a hash map, so it never reuses the same element
twice — even when the array contains duplicates (`[3, 3]`, target `6`
returns `[0, 1]`).

## `threeSum(nums, target)`

Returns every **unique** triplet `[a, b, c]` (sorted ascending within each
triplet) whose elements sum to `target`, or an empty array when none
exists. Triplets are deduplicated by value, and the input array is never
mutated. Uses the same input validation as `twoSum` (but requires at least
three elements).

## Requirements

- Node.js 18 or newer (uses the built-in `node:test` runner; no dependencies)

## Setup

From this project folder:

```bash
npm ci
```

## Run the tests

```bash
npm test
```

## Usage

```js
const { twoSum, threeSum } = require('./two-sum');

twoSum([2, 7, 11, 15], 9);    // [0, 1]
twoSum([3, 2, 4], 6);         // [1, 2]
twoSum([3, 3], 6);            // [0, 1]  (duplicates, not the same index twice)
twoSum([-1, -2, -3, -4, -5], -8); // [2, 4]
twoSum([1, 2, 3], 100);       // null    (no pair adds up)

threeSum([-1, 0, 1, 2, -1, -4], 0); // [[-1, -1, 2], [-1, 0, 1]]
threeSum([-2, 0, 0, 2, 2], 0);      // [[-2, 0, 2]]  (duplicates deduplicated)
threeSum([0, 0, 0, 0], 0);          // [[0, 0, 0]]   (only one unique triplet)
threeSum([1, 2, 3], 100);           // []           (no triplet adds up)
```
