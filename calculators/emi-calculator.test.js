const { test } = require('node:test');
const assert = require('node:assert');
const { calculateEmi } = require('./emi-calculator.js');
test('standard loan', () => {
  assert.deepStrictEqual(calculateEmi(100000, 12, 12),
    { emi: 8884.88, totalPayment: 106618.55, totalInterest: 6618.55 });
});
test('zero interest', () => {
  assert.deepStrictEqual(calculateEmi(12000, 0, 12),
    { emi: 1000, totalPayment: 12000, totalInterest: 0 });
});
test('invalid input throws', () => {
  assert.throws(() => calculateEmi(-1, 12, 12), RangeError);
  assert.throws(() => calculateEmi(1000, 12, 0), RangeError);
});
