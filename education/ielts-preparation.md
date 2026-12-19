# IELTS Preparation Resources

> IELTS tests English for study, work and migration. Prepare from official materials first; everything else is support.
> **Difficulty:** Beginner | **Time:** ~30 minutes | **Prerequisites:** none

## 1. Introduction — what is it?
Four skills — Listening, Reading, Writing, Speaking — scored in bands 0-9. Academic and General Training versions differ mainly in Reading/Writing tasks.

## 2. Purpose — why does it exist?
Universities and governments need one trusted English measure. Scores are typically valid for two years, so timing your test matters.

## 3. Real-world applications
Master's admissions and scholarships abroad, professional registration, migration.

## 4. How it works
Timed sections, band descriptors per skill, overall band is the average rounded to the nearest half band. Writing and Speaking are marked against public criteria: task response, coherence, vocabulary, grammar.

## 5. Architecture
A preparation system: official sample tests → error log → targeted drills per skill → full mocks under time → review against band descriptors.

## 6. Popular tools
Official owners first: the IELTS partners (British Council, IDP, Cambridge) publish format, sample questions and preparation hubs on their official IELTS sites. Verify current URLs from the test booking page you use; do not trust random file-sharing links.

## 7. Implementation
Baseline mock, then weekly cycle: 2 Reading, 2 Listening, 2 Writing with feedback, daily Speaking aloud. Track band per skill, not just overall.

## 8. Code example
```python
def overall_band(listening, reading, writing, speaking):
    avg = (listening + reading + writing + speaking) / 4
    # IELTS rounds to nearest half band (.25 up, .75 up)
    return round(avg * 2) / 2
print(overall_band(7.5, 7.0, 6.5, 7.0))  # 7.0
```

## 9. Best practices
Official materials as benchmark, timed practice, error log, speak daily, book only when mock bands are stable above target.

## 10. Common mistakes
Collecting PDFs instead of practising, memorised essays, ignoring Writing feedback, booking too early and wasting score validity.

## 11. Security considerations
Avoid pirated material and 'guaranteed band' sellers; protect passport/ID details when booking.

## 12. Performance considerations
Stamina is performance: full mocks at the same time of day as your test.

## 13. Project ideas
- **Beginner:** vocabulary + speaking streak tracker.
- **Intermediate:** Reading timer with True/False/Not Given drills.
- **Advanced:** writing feedback workflow with band-descriptor checklist.

## 14. Learning resources
Official IELTS partner sites (British Council Take IELTS, IELTS by IDP, ielts.org) — reach them from your booking confirmation to avoid fake sites.

## 15. Further reading
- [Gamification](gamification.md) — make daily practice stick.
