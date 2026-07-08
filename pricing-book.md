# Pricing Book — starting rates & typical line items

These are **placeholder starting points**, not gospel. Every market and every
business is different. Confirm the owner's real rates before you send a quote — a
gorgeous estimate at the wrong price still loses the job (or loses money).

Rates below are typical US small-market numbers as of 2026. `type` values:
`labor`, `material`, `equipment`, `fee`. Only `material` and `equipment` get the
materials markup; `labor` and `fee` are billed as-is.

---

## Global defaults (edit in each job's `settings`)
| Setting | Default | Notes |
|---|---|---|
| `markup_rate` | 0.15 | 10–25% on materials is common; trades that carry a lot of material go higher. |
| `deposit_rate` | 0.50 | 30–50% typical; enough to cover materials up front. |
| `tax_rate` | 0.0825 | Set to the owner's actual local rate. |
| `tax_base` | "all" | Use "materials" where labor is not taxable in the state. |
| `valid_days` | 30 | How long the price is honored. |

Every trade should also consider a **minimum charge** and a **trip/travel fee** —
these are the two lines owners forget and lose money on.

---

## Interior / exterior painting
Crew labor ~$50–65/hr. Paint ~$40–55/gal (premium), 1 gal ≈ 350–400 sq ft/coat.
| Line item | type | unit | rate |
|---|---|---|---|
| Surface prep — mask, patch, sand | labor | hr | 55 |
| Wall painting — cut in & roll | labor | hr | 55 |
| Second coat — walls | labor | hr | 55 |
| Ceilings | labor | hr | 55 |
| Trim & baseboard — brush finish | labor | hr | 60 |
| Doors — sand, prime, finish | labor | door | 45 |
| Premium interior paint | material | gal | 48 |
| Drywall patch & texture | material | lot | 40 |
| Supplies (rollers, tape, plastic) | material | lot | 85 |

## Landscaping
Crew labor ~$45–55/hr. Mulch ~$35–45/yd delivered; 1 yd ≈ 100 sq ft at 3" deep.
| Line item | type | unit | rate |
|---|---|---|---|
| Bed cleanup & weeding — crew | labor | hr | 48 |
| Remove & dispose old plantings | labor | hr | 48 |
| Hardwood mulch, delivered | material | yd | 42 |
| Shrubs & plantings, installed | material | ea | 34 |
| Steel edging | material | ft | 6 |
| Sod — supply & lay | material | sqft | 1.10 |
| Debris haul-off & dump fee | fee | load | 120 |

## House cleaning
Labor ~$40–50/hr per cleaner. Deep/move-out cleans price higher than recurring.
| Line item | type | unit | rate |
|---|---|---|---|
| Deep clean labor (per cleaner) | labor | hr | 45 |
| Inside oven & fridge | labor | hr | 45 |
| Interior windows & tracks | labor | hr | 45 |
| Baseboards & cabinet interiors | labor | hr | 45 |
| Supplies & eco products | material | kit | 35 |

## Mobile detailing
Labor ~$60–70/hr. Add a large-vehicle surcharge for trucks/SUVs/vans.
| Line item | type | unit | rate |
|---|---|---|---|
| Exterior wash, clay & hand wax | labor | hr | 65 |
| Interior vacuum, wipe & dress | labor | hr | 65 |
| Seat & carpet shampoo / extraction | labor | hr | 65 |
| Pet-hair removal | labor | hr | 65 |
| Clay bar & paint sealant | material | app | 55 |
| Products & consumables | material | kit | 40 |
| Large-vehicle surcharge | fee | veh | 30 |

## Handyman
Labor ~$65–85/hr. Almost always add a material-pickup / trip line.
| Line item | type | unit | rate |
|---|---|---|---|
| Handyman labor | labor | hr | 70 |
| Drywall patch, paint & touch-up | labor | hr | 70 |
| Door re-hang & hardware | labor | hr | 70 |
| TV / mount install & anchors | material | kit | 35 |
| Faucet / plumbing parts | material | set | 55 |
| Material pickup & trip | fee | trip | 45 |

## Pressure washing
Labor ~$55–65/hr. Soft-wash siding separately from flatwork.
| Line item | type | unit | rate |
|---|---|---|---|
| Flatwork pressure washing | labor | hr | 60 |
| House soft-wash — siding & eaves | labor | hr | 60 |
| Deck / fence wash & brighten | labor | hr | 60 |
| Mildew treatment — extra pass | material | app | 40 |
| Concrete sealer application | material | app | 90 |
| Detergents & degreaser | material | kit | 45 |

---

## How to extend
1. Copy the closest trade block.
2. Swap in the owner's real hourly/crew rate and their signature add-ons.
3. Set their `minimum` by adding a labor line, and always include their trip/fee.
4. Save the finished spec per business so the next quote is a quick edit.
