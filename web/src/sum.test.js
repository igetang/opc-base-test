import { test } from "node:test";
import assert from "node:assert/strict";

import { sum } from "./sum.js";

test("两数相加", () => {
  assert.equal(sum(2, 3), 5);
});
