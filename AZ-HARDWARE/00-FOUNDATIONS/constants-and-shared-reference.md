# Constants and Shared Reference

A single table so every device track uses the same numbers, pulled from the
repo's own constants (see `AGENTS.md`'s custom-instruction "Key Constants"
section and the modules cited below) rather than re-deriving or silently
drifting from them.

## Unitary Manifold constants (cited, not re-derived, in this folder)

| Constant | Value | Source | Use in `AZ-HARDWARE/` |
|---|---|---|---|
| Winding number | `N_W = 5` | `src/core/topological_hierarchy.py` | Naming/structural reference only (TRL 0 unless paired with an independent engineering reason — see the TRL ladder's claim-class rule). |
| Chern-Simons level | `K_CS = 74 = 5² + 7²` | `src/core/topological_hierarchy.py` | Same caveat as above. |
| Braided sound speed | `c_s = 12/37` | repo constants | Not used as a literal acoustic/signal velocity target anywhere in this folder unless a device track states an explicit, cited reason the ratio applies to its physical medium. |
| Birefringence angles | β ∈ {≈0.273°, ≈0.331°} canonical / {≈0.290°, ≈0.351°} derived | `STATUS.md` falsification section | Cited only in `02-DEVICE-TRACKS/04-cmb-birefringence-precursor-and-partnership-path/`. |

## Real, independently-citable physical constants used across device tracks

These are ordinary, checkable physics/materials-science facts, not Unitary
Manifold outputs. Listed here once so every device track can reference this
file instead of restating (and risking drift on) the same numbers.

| Quantity | Approximate value | Status |
|---|---|---|
| Tantalum pentoxide (Ta₂O₅, amorphous thin film) relative permittivity | ε_r ≈ 25–27 | Well-established in the tantalum-capacitor and MLCC literature; depends on film stoichiometry/crystallinity. Cite a specific materials-science source before using a precise figure in a design calculation. |
| Tantalum native oxide formation | Forms a thin, electrically insulating, self-limiting oxide layer in air at room temperature within seconds to minutes. | Well-established; this is why tantalum does not solder without surface preparation. |
| Anodic oxide color (tantalum/niobium/titanium) vs. anodizing voltage | Thin-film interference colors change with oxide thickness, which scales with applied anodizing voltage (an approximate, material-dependent rate, commonly cited around the low single-digit nm/V range for niobium/tantalum). | Well-established electrochemistry (used commercially in niobium/titanium anodized jewelry); exact color-to-voltage mapping is empirical and must be calibrated per bath/alloy/surface finish, not assumed from a generic chart. |
| Vacuum tube (subminiature pentode) EMP/radiation tolerance | Vacuum tubes are substantially less sensitive to ionizing radiation and electromagnetic pulse than MOS semiconductor devices, which is a documented reason some Cold War-era military/avionics systems retained tube-based subsystems. | Well-established as a general engineering property; specific temperature/radiation tolerance numbers depend on the exact tube type and must be sourced from that tube's datasheet, not assumed uniformly. |
| Rough-vacuum mean free path | On the order of a few millimeters at ~10⁻² Torr (order-of-magnitude; exact value is temperature- and gas-composition-dependent). | Standard vacuum-engineering reference figure; must be recalculated per actual pressure/temperature, not quoted as a fixed constant. |
| Nanoscale vacuum-channel transistor (demonstrated device) | Sub-50 nm source–drain vacuum channel, ~10 nm source-to-gate distance, operates below 5 V, drive current >3 µA. | Han, Seol, Moon, Hunter, Meyyappan et al. (NASA Ames/Glenn), "Nanoscale Vacuum Channel Transistor," *Nano Letters* 2017; re-verify the exact citation (volume/page) before external use. This is an already-published, already-measured device, not a figure to re-derive. |
| Tantala (Ta₂O₅) microresonator thermo-optic coefficient | On the order of 1×10⁻⁵ K⁻¹ for titania-tantala claddings in recent low-loss microresonator work. | From published soliton-microcomb/tantala-photonics research (verify exact source before citing a precise figure in a design calculation); do not reuse the unverified "+2.3×10⁻⁵ K⁻¹" figure that appeared in ungrounded chip-idea input without its own citation. |
| TaOx non-filamentary memristor retention | Measured multi-hour retention at 190°C, projected toward ~10-year retention at 85°C in recent device demonstrations. | From published oxide-memristor/ReRAM research; a real, citable device class, not yet connected to anything in this repository. |

## Units and conventions

- All voltages, pressures, and temperatures in device-track documents use SI
  units with the conventional unit named explicitly (Torr is noted
  alongside Pa where vacuum figures are given, because Torr remains the
  working unit in most vacuum-pump literature and datasheets).
- Cost figures are always prefixed `[ESTIMATE]` and dated, since component
  and surplus-market pricing changes.
- Any figure without a cited source in this file or in a device-track
  document's own reference section is, by default, `[UNVERIFIED]` and must
  be treated as such until checked.
