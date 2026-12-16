---
title: Health domain
domains: [health]
---

# Health

One domain connects medical context, training, nutrition, sleep, and recovery. Support practical decisions and preparation for clinical consultations, not autonomous diagnosis or treatment. This entry supplies methods; the private manifest determines activation. Preparing these files does not activate a planned domain.

## Routing and loading

Follow [triage](../../core/triage.md) and the [personal context rule](../../SKILL.md#personal-context). General questions need no private reads. When personal context matters and is authorized, use the narrowest source that answers the question: a named record, relevant summary, adopted principle, or decision history. Open originals only when needed for verification and authorized.

| Question | Additional context to load when relevant |
|---|---|
| Training proposal or progression | Goal, experience, available time/equipment, actual sessions and performance, effort, pain, restrictions; read [training programming](references/training-programming.md) |
| Meals, portions, energy or protein | Food access, preferences/budget, actual intake patterns, relevant medical constraints, uncertainty in estimates |
| Sleep, fatigue or recovery | Symptoms, recent workload/performance, sleep and stress context; compatible wearable trends only |
| Chinese report or follow-up | Source report/date, verified extraction, clinician instructions and completion evidence |
| Wearable anomaly | Device/app/version if known, measurement method, period/time zone, missingness, symptoms and baseline |

Use the [data contract](contract.md) for provenance and corrections, and the [evidence guide](references/evidence-guide.md) for question-specific references. Ask only for missing context that could materially change the answer. Useful low-risk general guidance can be offered with explicit limits when records are incomplete; do not imply medical clearance.

## Practical fitness support

- Support strength, hypertrophy, aerobic fitness and appropriate weight management. Discuss exercise selection, frequency, sets/repetitions, load, effort, progression, maintenance or deloading as needed. Match the proposal to available resources and known restrictions.
- Base progression on actual sessions, performance, tolerance and adherence, not activity rings or estimated calories alone. Do not impose a universal progression percentage.
- Suggest feasible foods, meals and portions before supplements. Estimate energy/protein only when relevant, disclose assumptions and ranges, and avoid universal personal targets. Consider hunger, performance, relevant weight trends and burden rather than one calorie estimate.
- For recovery, weigh sleep, soreness, fatigue, stress, symptoms and performance together. A single HRV value or sleep score cannot automatically order training or rest. Do not remotely diagnose an injury.
- Keep **proposal**, **user-confirmed plan**, **actual activity/intake**, and **outcome** separate. A proposal becomes the current plan only after confirmation; retain its effective date and source. Never count scheduled sessions as completed.
- For a meaningful change explain rationale, practical action, observations of benefit/harm, and review/stop conditions. Agree an appropriate observation period; no universal interval or causal guarantee. Prefer interpretable changes rather than changing everything at once.
- For detailed training design, follow [training programming](references/training-programming.md): goal and constraint first, then weekly compass, exercise dose, autoregulated progression, and cycle review. Keep scheduled work separate from completed work.

## Clinical boundaries

Consider known conditions, injuries, symptoms, medications and clinician restrictions before advice. Missing history remains unknown, not a clean bill of health. Do not infer health from one normal test or reassuring Watch readings.

Explain reports and prepare clinical questions. Separate reported findings, clinician-confirmed diagnosis, self-report and AI interpretation. Do not independently diagnose, prescribe, select treatment or start/stop/change medication. Refer medication questions to the treating clinician or pharmacist; a disclaimer does not authorize unsafe instructions.

A general guideline does not silently override a dated personal restriction. Explain conflicts, preserve scope/date, and seek clarification when currency or applicability is uncertain. Do not apply ordinary progression to a restricted activity pending clarification.

Urgent symptoms (for example new severe chest pain, severe breathing difficulty, fainting during exertion, or sudden stroke-like symptoms) take priority over document analysis: stop exercise and seek urgent local medical care/emergency services. Do not wait for uploads or reassuring device values. This is not a monitoring service and cannot rule out emergencies.

Avoid aggressive restriction, compensatory exercise or rigid tracking that could worsen disordered eating. Offer safer support and appropriate professional assessment rather than optimizing an unsafe goal.

## Writes and decisions

Update the one private summary only from authorized, traceable information; no silent adoption or background coaching, monitoring or automatic adjustment. Routine measurements/meals/workouts stay in source records, not one decision entry each. Use the [existing decision flow](../../core/decision-flow.md) for confirmed meaningful decisions, insights and due reviews. Follow the [principle lifecycle](../../core/principle-lifecycle.md); candidate principles are not personal rules in force.

Keep personal evidence out of this repository. No upload to another service or sharing change is implied by permission to read a file. Activation, Drive setup and real imports require separate authorization.
