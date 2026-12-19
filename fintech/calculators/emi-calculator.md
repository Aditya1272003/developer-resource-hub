# EMI Calculator

> EMI is the fixed monthly payment for a loan. This guide explains the maths and ships tested JavaScript you can reuse.
> **Difficulty:** Beginner | **Time:** ~30 minutes | **Prerequisites:** basic JavaScript

## 1. Introduction — what is it?
Equated Monthly Instalment: principal + interest, split into equal monthly payments. Banks use it for home, vehicle and personal loans.

## 2. Purpose — why does it exist?
Borrowers need one predictable number to budget; lenders need amortisation — early payments are mostly interest, later ones mostly principal.

## 3. Real-world applications
Loan comparison pages, Paisa City lessons, shop equipment financing decisions, salary planning.

## 4. How it works
EMI = P × r × (1+r)^n / ((1+r)^n − 1), where P is principal, r is monthly interest rate (annual ÷ 12 ÷ 100), n is months. If r = 0, EMI = P ÷ n.

## 5. Architecture
Pure function `calculateEmi(principal, annualRatePercent, months)` → `{ emi, totalPayment, totalInterest }`. UI, API or spreadsheet can all call the same tested core.

## 6. Popular tools
Any spreadsheet `PMT` function cross-checks the result. The reusable code is in [calculators/](../../calculators/README.md).

## 7. Implementation
Validate inputs (positive principal, non-negative rate, whole months), round money to 2 decimals only for display, never for internal maths.

## 8. Code example
```js
const { calculateEmi } = require('../../calculators/emi-calculator.js');
console.log(calculateEmi(100000, 12, 12));
// { emi: 8884.88, totalPayment: 106618.55, totalInterest: 6618.55 }
```
Tests: `node --test 'calculators/*.test.js'`

## 9. Best practices
Show total interest beside EMI, label examples as examples, include fees/taxes separately, never promise approval or rates.

## 10. Common mistakes
Using annual rate as monthly, rounding every month, hiding total cost, comparing EMIs with different tenures.

## 11. Security considerations
Calculators need no personal data; if you collect income or phone numbers, that becomes regulated data — collect less, encrypt, get consent.

## 12. Performance considerations
Trivial maths; cache nothing, but debounce UI input so typing stays smooth.

## 13. Project ideas
- **Beginner:** EMI form with the tested function.
- **Intermediate:** compare two loans side by side with total interest.
- **Advanced:** amortisation schedule with prepayment simulation.

## 14. Learning resources
Cross-check with your spreadsheet's `PMT` function and your bank's official EMI page before publishing numbers.

## 15. Further reading
- [Code snippets](../../code-snippets/README.md)
- [Business templates](../../business/templates/swot-and-business-plan.md)
