# Safety and Recapping Protocols

**Status:** Mandatory reading before any physical restoration work under
this folder. This supplements, and does not replace,
`00-FOUNDATIONS/safety-dual-use-and-export-awareness.md`.

## 1. Electrolytic capacitor recapping

- **Hazard:** aged electrolytic capacitors can fail explosively (vented
  electrolyte, in rare cases rupture) when powered after long storage or
  when already degraded; failed capacitors can also cause downstream
  damage to other components if a unit is powered without recapping.
- **Protocol:** for any unit more than ~20 years old, replace electrolytic
  capacitors proactively, in a known-good order (follow the unit's
  service manual / schematic if available), **before** first power-on,
  rather than powering on first and waiting for failure. Use a current-
  limited variac/bench supply for first power-on of any recapped unit as
  an additional precaution.
- **Disposal:** dispose of removed capacitors per local electronics-waste
  regulations; do not puncture or incinerate.

## 2. CRT high-voltage discharge

- **Hazard:** CRT-based oscilloscopes and displays store a dangerous high-
  voltage charge (commonly several kilovolts) on the CRT's anode cap and
  associated capacitance, which can remain present **after the unit is
  unplugged and for an extended time afterward**.
- **Protocol:** before any internal work on a CRT-based unit, perform a
  controlled discharge using an insulated, resistor-bled discharge tool
  (a bare-wire direct short is not an acceptable method — it can damage
  the CRT and does not safely dissipate the stored energy) connected from
  the anode cap to chassis ground, and visually confirm discharge before
  touching any internal high-voltage circuitry. This is a one-person-at-
  a-time task; do not perform CRT discharge without having read a
  model-specific service manual's discharge procedure first.

## 3. Legacy PCB-containing components

- **Hazard:** capacitors, transformers, and some other components
  manufactured before PCB (polychlorinated biphenyl) use was phased out
  (roughly pre-1980 in most jurisdictions) may contain PCB-based
  dielectric fluid or impregnation, a regulated hazardous material.
- **Protocol:** for any unit manufactured before ~1980, specifically
  inspect transformers and oil-filled/paper capacitors for markings
  indicating PCB content (e.g. "Askarel" or similar historical trade
  names) before any work that could breach the component's casing. Do not
  dispose of suspected PCB-containing components in ordinary waste or
  recycling streams; follow local hazardous-waste disposal requirements
  and, where uncertain, treat the component as hazardous until confirmed
  otherwise.

## 4. Lead solder and general handling

- **Hazard:** most vintage electronics use lead-tin solder; lead exposure
  risk is primarily from dust/fume inhalation during rework, not from
  simply handling an intact board.
- **Protocol:** use proper ventilation and avoid food/drink during active
  soldering/desoldering work; wash hands after handling; standard,
  well-established electronics-rework hygiene practice, not a novel
  requirement introduced by this program.

## 5. Tube-era high voltage

- **Hazard:** vacuum-tube equipment commonly operates internal plate
  voltages well above mains voltage (several hundred volts is typical).
- **Protocol:** treat any tube-era chassis as energized until confirmed
  otherwise with a meter, even when switched off, due to charge retention
  in filter capacitors; follow the same discharge discipline as the CRT
  protocol above before touching internal high-voltage nodes.

## Mandatory pre-work checklist (every unit, every restoration session)

1. Unit's era and known hazard classes identified (recap need, CRT
   presence, pre-1980 PCB-component risk, tube high-voltage) per the
   sections above.
2. Visual inspection completed and documented (per `roadmap.md` Phase 1)
   before any power-on.
3. Discharge/recap work completed per the relevant protocol before
   powering on for the first time.
4. First power-on performed current-limited (variac or current-limited
   bench supply), not directly from mains.

No unit in this program skips this checklist, regardless of how minor
the restoration appears to be.
