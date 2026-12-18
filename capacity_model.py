"""
Capacity model for the two Cascadia Compute case studies.

Every number that appears in the case documents is derived here from a stated
given or a stated assumption. Nothing is typed into a document by hand.

Three kinds of number, tagged throughout:
  GIVEN    someone outside the program states it: the lease, the contract,
           the facility as-built drawings, the utility's interconnect study.
  DERIVED  arithmetic on givens and assumptions. Shown with its formula.
  ASSUMED  the program manager chose it. Each one names what would measure it.

Standard library only.

    python capacity_model.py
"""

HOURS_PER_YEAR = 8760
WEEKS_PER_MONTH = 4.33


def rule(title=""):
    print("\n" + "=" * 78)
    if title:
        print(title)
        print("=" * 78)


def line(label, value, note=""):
    print(f"  {label:<46} {value:>14}  {note}")


# ===========================================================================
# CASE 1: THE QUINCY RETROFIT
# ===========================================================================

class Quincy:
    """Two leased colocation halls going from 10 kW to 30 kW per rack."""

    # ---- GIVEN -----------------------------------------------------------
    halls = 2                    # lease
    mw_per_hall = 6.0            # lease: 12 MW contracted across two halls
    positions_per_hall = 600     # as-built floor plan: physical rack positions
    kw_per_rack_now = 10.0       # rack PDU metering, current average
    kw_per_rack_target = 30.0    # customer hardware specification
    program_months = 9           # signed customer commitment
    windows_per_week_per_hall = 2  # lease MSA: two 4-hour windows per week
    window_hours = 4             # lease MSA
    rows_per_pod = 2             # floor plan: racks face across a contained aisle
    racks_per_row = 10           # floor plan

    # ---- ASSUMED ---------------------------------------------------------
    windows_per_pod = 2          # one electrical, one mechanical.
                                 # MEASURED BY: the pilot pod.
    decom_racks_per_week_per_hall = 60   # customer's decommissioning crew rate.
                                 # MEASURED BY: the customer's wave 0.
                                 # NOT a coincidence that this matches window
                                 # throughput: it was negotiated to match.

    # ---- SCHEDULE ANCHORS (assumed, from the phased plan) -----------------
    pilot_complete_month = 3.5   # pod 1 of Hall A, including a 14-day load test
    hall_b_start_month = 5.0     # when the second crew finishes shadowing
    test_and_handover_months = 0.9  # integrated full-load test, plan, acceptance

    # ---- DERIVED ---------------------------------------------------------
    @property
    def total_mw(self):
        return self.mw_per_hall * self.halls

    @property
    def total_positions(self):
        return self.positions_per_hall * self.halls

    @property
    def racks_now_per_hall(self):
        """Power-limited rack count at today's density."""
        return int(self.mw_per_hall * 1000 / self.kw_per_rack_now)

    @property
    def racks_after_per_hall(self):
        """Power-limited rack count at target density. Power is unchanged."""
        return int(self.mw_per_hall * 1000 / self.kw_per_rack_target)

    @property
    def racks_per_pod(self):
        return self.rows_per_pod * self.racks_per_row

    @property
    def pods_per_hall(self):
        return self.racks_after_per_hall // self.racks_per_pod

    @property
    def kw_per_pod(self):
        return self.racks_per_pod * self.kw_per_rack_target

    @property
    def racks_to_decom_per_pod(self):
        """Old racks that must come out to free the power one new pod needs."""
        return int(self.kw_per_pod / self.kw_per_rack_now)

    # ---- THE TWO COMPETING CONSTRAINTS -----------------------------------
    @property
    def pods_per_week_window_limited(self):
        return self.windows_per_week_per_hall / self.windows_per_pod

    @property
    def pods_per_week_decom_limited(self):
        return self.decom_racks_per_week_per_hall / self.racks_to_decom_per_pod

    @property
    def pods_per_week_actual(self):
        return min(self.pods_per_week_window_limited, self.pods_per_week_decom_limited)

    @property
    def binding_constraint(self):
        if self.pods_per_week_window_limited < self.pods_per_week_decom_limited:
            return "change windows (Cascadia)"
        if self.pods_per_week_decom_limited < self.pods_per_week_window_limited:
            return "decommissioning rate (customer)"
        return "both, equally"

    @property
    def weeks_per_hall(self):
        return self.pods_per_hall / self.pods_per_week_actual

    def program_end_month(self, windows_per_pod=None, decom_rate=None):
        """When both halls are done and handed over, for a given pair of rates.

        Hall A's first pod is the pilot, so Hall A has one fewer pod to run
        afterwards. Hall B starts when the second crew is trained and runs the
        full ten. Whichever hall finishes last sets the handover date.
        """
        w = windows_per_pod or self.windows_per_pod
        d = decom_rate or self.decom_racks_per_week_per_hall
        pods_wk = min(self.windows_per_week_per_hall / w,
                      d / self.racks_to_decom_per_pod)
        hall_a_end = self.pilot_complete_month + \
            ((self.pods_per_hall - 1) / pods_wk) / WEEKS_PER_MONTH
        hall_b_end = self.hall_b_start_month + \
            (self.pods_per_hall / pods_wk) / WEEKS_PER_MONTH
        return max(hall_a_end, hall_b_end) + self.test_and_handover_months

    def report(self):
        rule("CASE 1: THE QUINCY RETROFIT")

        print("\nGIVEN (lease, floor plan, metering, customer contract)")
        line("Halls", self.halls)
        line("Contracted power per hall", f"{self.mw_per_hall:.0f} MW")
        line("Physical rack positions per hall", self.positions_per_hall)
        line("Current average rack draw", f"{self.kw_per_rack_now:.0f} kW")
        line("Target rack draw (customer hardware)", f"{self.kw_per_rack_target:.0f} kW")
        line("Program duration", f"{self.program_months} months")
        line("Change windows per week per hall", self.windows_per_week_per_hall,
             f"({self.window_hours} h each = {self.windows_per_week_per_hall * self.window_hours} h/week)")
        line("Pod shape", f"{self.rows_per_pod} rows x {self.racks_per_row} racks",
             "one contained aisle")

        print("\nASSUMED (the pilot measures both)")
        line("Change windows per pod", self.windows_per_pod, "1 electrical + 1 mechanical")
        line("Customer decom rate per hall", f"{self.decom_racks_per_week_per_hall}/week")

        print("\nDERIVED: how many racks, before and after")
        line("Total contracted power", f"{self.total_mw:.0f} MW",
             f"= {self.mw_per_hall:.0f} MW x {self.halls} halls")
        line("Racks powered now, per hall", self.racks_now_per_hall,
             f"= 6,000 kW / {self.kw_per_rack_now:.0f} kW")
        line("Racks powered after, per hall", self.racks_after_per_hall,
             f"= 6,000 kW / {self.kw_per_rack_target:.0f} kW")
        line("Positions left empty, per hall",
             self.positions_per_hall - self.racks_after_per_hall,
             f"= {self.positions_per_hall} - {self.racks_after_per_hall}")
        line("Racks powered now, both halls", self.racks_now_per_hall * self.halls)
        line("Racks powered after, both halls", self.racks_after_per_hall * self.halls)
        print("    Note: power is unchanged at 12 MW. The retrofit frees SPACE, not power.")
        print("    The empty positions have no power to serve them, which is why their")
        print("    use is a separate negotiation with the landlord, not program scope.")

        print("\nDERIVED: the unit of work")
        line("Racks per pod", self.racks_per_pod,
             f"= {self.rows_per_pod} rows x {self.racks_per_row} racks")
        line("Pods per hall", self.pods_per_hall,
             f"= {self.racks_after_per_hall} racks / {self.racks_per_pod} per pod")
        line("Pods, both halls", self.pods_per_hall * self.halls)
        line("Power per converted pod", f"{self.kw_per_pod:.0f} kW",
             f"= {self.racks_per_pod} x {self.kw_per_rack_target:.0f} kW")
        print("    A pod is the smallest finishable unit because containment encloses")
        print("    an aisle, and an aisle is bounded by the two rows that face it.")
        print("    You cannot hand over half a contained aisle.")

        print("\nDERIVED: the coupling between the two organizations")
        line("Old racks to retire per new pod", self.racks_to_decom_per_pod,
             f"= {self.kw_per_pod:.0f} kW / {self.kw_per_rack_now:.0f} kW")
        line("Check: pods per hall x racks retired",
             self.pods_per_hall * self.racks_to_decom_per_pod,
             f"vs {self.racks_now_per_hall} racks present")
        assert self.pods_per_hall * self.racks_to_decom_per_pod == self.racks_now_per_hall
        print("    Exact. Every old rack in the hall is retired to power exactly one")
        print("    twentieth of the new build. Cascadia cannot convert a pod until the")
        print("    customer has freed 600 kW by retiring 60 racks.")

        print("\nDERIVED: which constraint binds")
        line("Pods per week, window-limited", f"{self.pods_per_week_window_limited:.2f}",
             f"= {self.windows_per_week_per_hall} windows / {self.windows_per_pod} per pod")
        line("Pods per week, decom-limited", f"{self.pods_per_week_decom_limited:.2f}",
             f"= {self.decom_racks_per_week_per_hall} racks / {self.racks_to_decom_per_pod} per pod")
        line("Binding constraint", self.binding_constraint)
        line("Pods per week achieved", f"{self.pods_per_week_actual:.2f}")
        line("Weeks per hall", f"{self.weeks_per_hall:.0f}",
             f"= {self.pods_per_hall} pods / {self.pods_per_week_actual:.2f} per week")
        line("Months per hall", f"{self.weeks_per_hall / WEEKS_PER_MONTH:.1f}")
        print("    The two rates match exactly, and that is deliberate rather than")
        print("    lucky. The 60-rack weekly commitment was negotiated with the")
        print("    customer to match the window throughput, so neither side carries")
        print("    idle capacity and neither side has an excuse. The cost of that")
        print("    choice is zero slack: a miss by either organization moves the date.")

        print("\nSCHEDULE: how the pods become a date")
        line("Pilot pod complete (pod 1, Hall A)", f"M{self.pilot_complete_month}", "assumed")
        line("Hall A remaining pods", self.pods_per_hall - 1,
             f"= {self.pods_per_hall} - 1 pilot")
        line("Hall A complete",
             f"M{self.pilot_complete_month + ((self.pods_per_hall - 1) / self.pods_per_week_actual) / WEEKS_PER_MONTH:.1f}",
             f"= M{self.pilot_complete_month} + {self.pods_per_hall - 1} weeks")
        line("Hall B starts (second crew trained)", f"M{self.hall_b_start_month}", "assumed")
        line("Hall B complete",
             f"M{self.hall_b_start_month + (self.pods_per_hall / self.pods_per_week_actual) / WEEKS_PER_MONTH:.1f}",
             f"= M{self.hall_b_start_month} + {self.pods_per_hall} weeks")
        line("Test, plan update, acceptance",
             f"{self.test_and_handover_months} months", "assumed")
        line("Program complete", f"M{self.program_end_month():.1f}",
             f"against a {self.program_months}-month commitment")
        line("Margin", f"{self.program_months - self.program_end_month():.1f} months")

        print("\nSENSITIVITY: the two assumptions the pilot exists to test")
        print(f"  {'windows/pod':>12}  {'pods/week':>10}  {'weeks/hall':>11}  {'program ends':>13}  verdict")
        for w in (2, 3, 4):
            pods_wk = min(self.windows_per_week_per_hall / w,
                          self.pods_per_week_decom_limited)
            end = self.program_end_month(windows_per_pod=w)
            verdict = f"fits, {self.program_months - end:.1f} mo margin" if end <= self.program_months \
                else f"MISSES by {end - self.program_months:.1f} mo"
            print(f"  {w:>12}  {pods_wk:>10.2f}  {self.pods_per_hall / pods_wk:>11.0f}  {end:>12.1f}   {verdict}")
        print(f"\n  {'racks/week':>12}  {'pods/week':>10}  {'weeks/hall':>11}  {'program ends':>13}  verdict")
        for d in (60, 50, 40, 30):
            pods_wk = min(self.pods_per_week_window_limited,
                          d / self.racks_to_decom_per_pod)
            end = self.program_end_month(decom_rate=d)
            verdict = f"fits, {self.program_months - end:.1f} mo margin" if end <= self.program_months \
                else f"MISSES by {end - self.program_months:.1f} mo"
            print(f"  {d:>12}  {pods_wk:>10.2f}  {self.pods_per_hall / pods_wk:>11.0f}  {end:>12.1f}   {verdict}")
        print("\n    Read the two tables together. Three windows per pod misses by about")
        print("    two weeks. Fifty racks a week still fits. The program is more exposed to")
        print("    Cascadia's own crew than to the customer's, and that is worth")
        print("    saying to the sponsor.")

        self.power_ledger()

    def power_ledger(self):
        print("\nTHE POWER LEDGER, one hall, start and first four cycles")
        print("  The hall is at its 6 MW cap on day one. Nothing can be converted")
        print("  until something is retired. This ledger is the program's real")
        print("  tracking artifact: committed power, by whom, and what is free.")
        print()
        print(f"  {'step':<34} {'old racks':>10} {'old kW':>9} {'new kW':>9} {'free kW':>9}")
        old = self.racks_now_per_hall
        new_pods = 0
        rows = [("Start: hall full at 10 kW", old, 0)]
        for i in range(1, 5):
            rows.append((f"Customer retires {self.racks_to_decom_per_pod} racks (wave {i-1})",
                         old - self.racks_to_decom_per_pod * i, new_pods))
            new_pods = i
            rows.append((f"Cascadia converts pod {i}",
                         old - self.racks_to_decom_per_pod * i, new_pods))
        for label, o, p in rows:
            okw = o * self.kw_per_rack_now
            nkw = p * self.kw_per_pod
            free = self.mw_per_hall * 1000 - okw - nkw
            print(f"  {label:<34} {o:>10} {okw:>9,.0f} {nkw:>9,.0f} {free:>9,.0f}")
        print("    ...repeating until 0 old racks and 10 new pods, both at 6,000 kW.")
        print("    Wave 0 is the one with nowhere to migrate to: the customer has to")
        print("    consolidate existing workload onto remaining racks to create it.")


# ===========================================================================
# CASE 2: THE COLUMBIA BASIN AI CAMPUS
# ===========================================================================

class ColumbiaBasin:
    """A greenfield liquid-cooled GPU campus the utility cannot fully power."""

    # ---- GIVEN -----------------------------------------------------------
    contract_it_mw = 150.0       # signed contract, IT load
    contract_month = 24          # signed contract
    penalty_month = 27           # signed contract
    utility_phase1_facility_mw = 60.0   # interconnect study
    utility_phase1_month = 18           # interconnect study
    utility_phase2_facility_mw = 112.5  # interconnect study
    utility_phase2_month = 36           # interconnect study

    # ---- ASSUMED ---------------------------------------------------------
    pue_evaporative = 1.15       # design target with cooling towers
    pue_dry = 1.25               # design target without a water right
    kw_per_rack = 120.0          # rack-scale system nameplate
    accel_per_rack = 72          # rack-scale system configuration
    commissioning_weeks = 2      # L4 + L5 after energization
    bringup_weeks_low = 8
    bringup_weeks_high = 12

    # ---- DERIVED ---------------------------------------------------------
    def it_from_facility(self, facility_mw, pue):
        return facility_mw / pue

    def facility_from_it(self, it_mw, pue):
        return it_mw * pue

    def racks(self, it_mw):
        return int(it_mw * 1000 / self.kw_per_rack)

    def accelerators(self, racks):
        return racks * self.accel_per_rack

    def usable_dates(self, energize_month):
        """Energization is a utility milestone. Usable is a customer milestone.

        Between them sit commissioning levels 4 and 5, then cluster bring-up
        and burn-in. Returns both ends of the burn-in range plus the date to
        commit to externally (the long end, rounded up to the half month).
        """
        energize = float(energize_month)
        l5 = energize + self.commissioning_weeks / WEEKS_PER_MONTH
        low = l5 + self.bringup_weeks_low / WEEKS_PER_MONTH
        high = l5 + self.bringup_weeks_high / WEEKS_PER_MONTH
        commit = -(-high * 2 // 1) / 2          # round up to the next half month
        return {"energize": energize, "l5": l5, "low": low,
                "high": high, "commit": commit}

    def report(self):
        rule("CASE 2: THE COLUMBIA BASIN AI CAMPUS")

        print("\nGIVEN (signed contract, utility interconnect study)")
        line("Contracted IT load", f"{self.contract_it_mw:.0f} MW")
        line("Contract date / penalties begin",
             f"M{self.contract_month} / M{self.penalty_month}")
        line("Utility: phase one", f"{self.utility_phase1_facility_mw:.0f} MW facility",
             f"by month {self.utility_phase1_month}")
        line("Utility: phase two", f"+{self.utility_phase2_facility_mw:.1f} MW facility",
             f"by month {self.utility_phase2_month}")

        print("\nASSUMED (design targets and vendor configuration)")
        line("PUE, evaporative / dry cooling",
             f"{self.pue_evaporative} / {self.pue_dry}")
        line("Rack density", f"{self.kw_per_rack:.0f} kW")
        line("Accelerators per rack", self.accel_per_rack,
             "consistent with a current rack-scale system")
        line("Commissioning L4+L5 after energization", f"{self.commissioning_weeks} weeks")
        line("Bring-up and burn-in",
             f"{self.bringup_weeks_low} to {self.bringup_weeks_high} weeks")

        print("\nDERIVED: what the contract actually asks for")
        full_racks = self.racks(self.contract_it_mw)
        line("Racks at full capacity", f"{full_racks:,}",
             f"= 150,000 kW / {self.kw_per_rack:.0f} kW")
        line("Accelerators at full capacity", f"{self.accelerators(full_racks):,}",
             f"= {full_racks:,} x {self.accel_per_rack}")
        for pue, label in ((self.pue_evaporative, "evaporative"), (self.pue_dry, "dry cooling")):
            line(f"Interconnect needed at PUE {pue} ({label})",
                 f"{self.facility_from_it(self.contract_it_mw, pue):.0f} MW",
                 f"= 150 MW x {pue}")
        print("    THE UNIT TRAP: the contract is written in IT megawatts and the")
        print("    utility speaks in facility megawatts. A 150 MW IT contract needs")
        print(f"    {self.facility_from_it(self.contract_it_mw, self.pue_evaporative):.0f} MW of interconnect, not 150.")

        print("\nDERIVED: what phase one actually delivers")
        for pue in (self.pue_evaporative, self.pue_dry):
            it = self.it_from_facility(self.utility_phase1_facility_mw, pue)
            r = self.racks(it)
            line(f"Phase one IT load at PUE {pue}", f"{it:.1f} MW",
                 f"= {self.utility_phase1_facility_mw:.0f} MW / {pue}")
            line("   racks / accelerators", f"{r:,} / {self.accelerators(r):,}")
            line("   share of contract", f"{it / self.contract_it_mw:.0%}")
        gap = self.contract_it_mw - self.it_from_facility(
            self.utility_phase1_facility_mw, self.pue_evaporative)
        g1 = self.usable_dates(self.utility_phase1_month)
        g2 = self.usable_dates(self.utility_phase2_month)
        line("IT shortfall after phase one", f"{gap:.0f} MW",
             f"from M{g1['commit']:.1f} to M{g2['commit']:.1f}, about {g2['commit'] - g1['commit']:.0f} months")
        print(f"    The utility's \"remaining {self.utility_phase2_facility_mw:.1f} MW\" is facility power. The IT gap")
        print(f"    it closes is about {gap:.0f} MW. Those are different numbers and a program")
        print("    manager who conflates them will under-request interconnect.")

        print("\nDERIVED: energized is not usable")
        p1 = self.usable_dates(self.utility_phase1_month)
        line("Utility energizes phase one", f"M{p1['energize']:.1f}", "given")
        line("L4 + L5 complete", f"M{p1['l5']:.1f}",
             f"= M{p1['energize']:.0f} + {self.commissioning_weeks} weeks")
        line("Usable, short end of burn-in", f"M{p1['low']:.1f}",
             f"= M{p1['l5']:.1f} + {self.bringup_weeks_low} weeks")
        line("Usable, long end of burn-in", f"M{p1['high']:.1f}",
             f"= M{p1['l5']:.1f} + {self.bringup_weeks_high} weeks")
        line("Internal target", f"M{p1['low']:.1f}", "plan the work to the short end")
        line("Committed to the customer", f"M{p1['commit']:.1f}",
             "the long end, rounded up")
        line("Margin between them",
             f"{self.bringup_weeks_high - self.bringup_weeks_low} weeks",
             "held in burn-in, where every upstream slip lands")
        print("    A building that is energized is not a cluster that is usable. The")
        print("    customer's date sits about three months after the power comes on.")
        print("    Commit to the long end and work to the short end; the gap between")
        print("    them is the only buffer this program has.")

        print("\nDERIVED: the same arithmetic for full capacity")
        p2 = self.usable_dates(self.utility_phase2_month)
        line("Utility energizes the balance", f"M{p2['energize']:.1f}", "given")
        line("Full capacity usable", f"M{p2['commit']:.1f}",
             f"= M{p2['energize']:.0f} + commissioning + burn-in")
        gap_months = p2['commit'] - self.contract_month
        line("Contract date for full capacity", f"M{self.contract_month}")
        line("Shortfall against the contract", f"{gap_months:.1f} months",
             f"M{self.contract_month} to M{p2['commit']:.1f}")

        print("\nTHE GAP, stated plainly")
        it1 = self.it_from_facility(self.utility_phase1_facility_mw, self.pue_evaporative)
        print(f"    Contract: {self.contract_it_mw:.0f} MW IT, usable, at month {self.contract_month}.")
        print(f"    Deliverable: about {it1:.0f} MW IT, usable, at month {p1['commit']:.1f}.")
        print(f"    That is {it1 / self.contract_it_mw:.0%} of the contract, {self.contract_month - p1['commit']:.1f} months early.")
        print(f"    The other {self.contract_it_mw - it1:.0f} MW is not usable until about month {p2['commit']:.1f},")
        print(f"    which is {gap_months:.1f} months after the contract date and {p2['commit'] - self.penalty_month:.1f} months into penalties.")
        print("    No decision inside the program closes that gap. The utility owns it.")
        print("    That is why the first deliverable is a decision memo, not a schedule.")


# ===========================================================================
# SHARED: what a point of PUE is worth
# ===========================================================================

def pue_side_example():
    rule("SIDE EXAMPLE: WHAT A POINT OF PUE IS WORTH")
    it_mw, pue_a, pue_b, price = 50.0, 1.15, 1.45, 0.07
    fa, fb = it_mw * pue_a, it_mw * pue_b
    gap = fb - fa
    gwh = gap * HOURS_PER_YEAR / 1000
    cost = gap * 1000 * HOURS_PER_YEAR * price
    line("Two sites, identical IT load", f"{it_mw:.0f} MW")
    line(f"Facility draw at PUE {pue_a}", f"{fa:.1f} MW", f"= {it_mw:.0f} x {pue_a}")
    line(f"Facility draw at PUE {pue_b}", f"{fb:.1f} MW", f"= {it_mw:.0f} x {pue_b}")
    line("Overhead gap", f"{gap:.0f} MW")
    line("Annual energy difference", f"{gwh:,.0f} GWh",
         f"= {gap:.0f} MW x {HOURS_PER_YEAR:,} h")
    line("Annual cost difference", f"${cost/1e6:,.0f}M", f"at ${price}/kWh (NOTE: verify the local price)")
    print("    The money is the smaller point. The larger one is that the higher-PUE")
    print(f"    site has to source {gap:.0f} MW more interconnect for the same compute.")
    print("    Before concluding the 1.15 site is better designed, ask about climate,")
    print("    water use, and load factor. A cold site with free cooling wins on PUE")
    print("    regardless of how well it was engineered.")


if __name__ == "__main__":
    Quincy().report()
    ColumbiaBasin().report()
    pue_side_example()
    rule()
    print("All assertions passed. Every figure above is reproducible from the")
    print("GIVEN and ASSUMED values at the top of each class. Change one and rerun.")
