# two-sum

Finds the indices of the two numbers in an array that add up to a target
value — the classic "two sum" problem.

`twoSum(nums, target)` returns `[i, j]` with `i < j`, or `null` when no pair
adds up to `target`. Invalid input (a non-array, fewer than two elements,
non-numeric entries, or a non-finite `target`) throws with a clear message.

Uses a single pass with a hash map, so it never reuses the same element
twice — even when the array contains duplicates (`[3, 3]`, target `6`
returns `[0, 1]`).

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
const { twoSum } = require('./two-sum');

twoSum([2, 7, 11, 15], 9);    // [0, 1]
twoSum([3, 2, 4], 6);         // [1, 2]
twoSum([3, 3], 6);            // [0, 1]  (duplicates, not the same index twice)
twoSum([-1, -2, -3, -4, -5], -8); // [2, 4]
twoSum([1, 2, 3], 100);       // null    (no pair adds up)
```
