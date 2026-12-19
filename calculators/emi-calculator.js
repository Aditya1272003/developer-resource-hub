'use strict';
/** EMI calculator. Educational example; label results as estimates. */
function calculateEmi(principal, annualRatePercent, months) {
  if (!Number.isFinite(principal) || principal <= 0) throw new RangeError('principal must be > 0');
  if (!Number.isFinite(annualRatePercent) || annualRatePercent < 0) throw new RangeError('rate must be >= 0');
  if (!Number.isInteger(months) || months <= 0) throw new RangeError('months must be a positive integer');
  const r = annualRatePercent / 12 / 100;
  const emi = r === 0 ? principal / months
    : (principal * r * Math.pow(1 + r, months)) / (Math.pow(1 + r, months) - 1);
  const round2 = (x) => Math.round(x * 100) / 100;
  return { emi: round2(emi), totalPayment: round2(emi * months), totalInterest: round2(emi * months - principal) };
}
module.exports = { calculateEmi };
