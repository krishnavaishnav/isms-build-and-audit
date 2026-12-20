#!/usr/bin/env python3
"""Write the Statement of Applicability. Labels are short descriptions in my own words, not ISO text."""
import csv
from pathlib import Path

# number | my label | applicable | linked risks | reason
ROWS = """
5.1|Security policies|Yes||Policies set direction for all other controls
5.2|Security roles|Yes||Every risk and control needs a named owner
5.3|Splitting conflicting duties|Yes|R-12|Stops one person creating and paying a supplier
5.4|Management support for security|Yes||Managers must apply the rules in their teams
5.5|Contact with authorities|Yes|R-05|Needed for personal data breaches and serious incidents
5.6|Contact with specialist groups|Yes||Early warning on threats to payment software
5.7|Threat information|Yes|R-09|Helps decide which vulnerabilities to fix first
5.8|Security in projects|Yes||New bank integrations are run as projects
5.9|Asset list|Yes||Needed to know what to protect
5.10|Acceptable use|Yes|R-13|Sets the rules for AI tools and customer data
5.11|Return of assets|Yes|R-01|Part of the leaver process
5.12|Classifying information|Yes|R-13|Customer payment data needs the strictest handling
5.13|Labelling information|Yes||Supports classification in shared documents
5.14|Sending information safely|Yes|R-13|Files are exchanged with banks every day
5.15|Access rules|Yes|R-01|Access is given by role and need
5.16|Managing identities|Yes|R-01|One identity for each person
5.17|Passwords and other secrets|Yes|R-02|Protects administrator sign-in
5.18|Granting and removing access|Yes|R-01, R-12|Removes access when people leave or change role
5.19|Supplier security|Yes|R-06|Six suppliers are critical to the service
5.20|Security terms in contracts|Yes|R-06|Passes bank requirements on to suppliers
5.21|Risk in the technology supply chain|Yes|R-06|Suppliers also rely on their own suppliers
5.22|Reviewing suppliers|Yes|R-06|Critical suppliers are reviewed every year
5.23|Cloud services|Yes|R-06, R-07|The whole product runs in the cloud
5.24|Preparing for incidents|Yes|R-05|Banks expect a tested process
5.25|Assessing events|Yes|R-05|Decides what counts as an incident
5.26|Responding to incidents|Yes|R-05|Includes telling affected customers on time
5.27|Learning from incidents|Yes||Every serious incident gets a review
5.28|Collecting evidence|Yes||Needed for disputes and investigations
5.29|Security during disruption|Yes|R-04|Security must hold during a recovery
5.30|Technology readiness for continuity|Yes|R-04, R-07|Recovery targets are promised to banks
5.31|Legal and contract requirements|Yes|R-05|Bank contracts add duties beyond the law
5.32|Intellectual property|Yes||Covers open source licences
5.33|Protecting records|Yes|R-11|Reconciliation reports must be kept unchanged
5.34|Privacy|Yes|R-11|Payment files contain personal data
5.35|Independent security review|Yes||Internal audit and yearly penetration test
5.36|Checking compliance with policies|Yes||Managers check their own areas
5.37|Written operating procedures|Yes||Needed for on-call work
6.1|Background checks|Yes||Required by several bank contracts
6.2|Employment terms|Yes||Security duties are in every contract
6.3|Awareness and training|Yes|R-10, R-13|People are the first defence against phishing
6.4|Disciplinary process|Yes||Gives the rules consequences
6.5|Duties after leaving|Yes|R-01|Access ends and confidentiality continues
6.6|Confidentiality agreements|Yes||Signed by staff, contractors and suppliers
6.7|Remote working|Yes||Most people work from home part of the week
6.8|Reporting events|Yes|R-10|Fast reports limit the damage
7.1|Office security boundary|Yes||The office holds laptops and visitors
7.2|Entry control|Yes||Badge access to the office
7.3|Securing rooms|Yes||Meeting rooms are used for bank calls
7.4|Monitoring the office|Yes||Provided by the landlord and checked yearly
7.5|Physical threats|Yes||Fire and flood risk for the office
7.6|Working in secure areas|Yes||Applies to the locked network cabinet
7.7|Clear desk and screen|Yes||Screens can show payment data
7.8|Placing equipment safely|Yes||Covers office network equipment
7.9|Equipment away from the office|Yes||All laptops leave the office
7.10|Storage media|Yes||USB storage is blocked and exceptions are logged
7.11|Power and other utilities|No||Excluded, see exclusions.md
7.12|Cabling|No||Excluded, see exclusions.md
7.13|Maintaining equipment|Yes||Laptops and office network
7.14|Disposing of equipment|Yes||Laptops hold cached data
8.1|User devices|Yes||Managed laptops only
8.2|Privileged access|Yes|R-01, R-02|Nine people administer production
8.3|Limiting access to information|Yes||Each bank sees only its own data
8.4|Access to source code|Yes||Protects product integrity
8.5|Secure sign-in|Yes|R-02, R-10|Second factor for every system
8.6|Capacity|Yes||Month-end volume is four times normal
8.7|Malware protection|Yes|R-09|Laptops and uploaded files
8.8|Technical vulnerabilities|Yes|R-09|Fix times depend on severity
8.9|Configuration|Yes||Cloud settings are kept as code
8.10|Deleting information|Yes|R-08, R-11|Customer data is deleted at contract end
8.11|Masking data|Yes|R-08|Support exports hide account numbers
8.12|Preventing data leaks|Yes|R-08, R-13|Blocks uploads of payment files
8.13|Backups|Yes|R-04|Backups are tested by restoring them
8.14|Spare capacity|Yes|R-04, R-07|Service runs in two zones
8.15|Logging|Yes|R-02|Administrator actions are recorded
8.16|Monitoring|Yes|R-02|Alerts go to the on-call engineer
8.17|Clock synchronisation|Yes||Payment matching depends on correct times
8.18|Powerful system tools|Yes||Limited to production administrators
8.19|Installing software|Yes||Only through the deployment pipeline
8.20|Network security|Yes||Cloud and office networks
8.21|Network services|Yes||Private links to some banks
8.22|Separating networks|Yes||Production is separate from everything else
8.23|Web filtering|Yes|R-10|Blocks known phishing sites
8.24|Encryption|Yes||Data is encrypted stored and in transit
8.25|Secure development process|Yes|R-03|Security steps are built into the pipeline
8.26|Security requirements for software|Yes||Agreed before work starts
8.27|Secure design principles|Yes||Customer data is separated by design
8.28|Secure coding|Yes|R-09|Code review and automated checks
8.29|Security testing|Yes|R-03|Tests run before every release
8.30|Outsourced development|No||Excluded, see exclusions.md
8.31|Separate environments|Yes|R-03|Development, test and production
8.32|Change management|Yes|R-03|Changes need approval from a second person
8.33|Test data|Yes|R-08|Only generated data in test
8.34|Protecting systems during audits|Yes||Audit access is read-only and time-limited
"""

PARTLY = {"5.30", "8.12"}  # open actions in treatment-plan.md

out = Path(__file__).parent.parent / "1-build" / "statement-of-applicability.csv"
with out.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(["control", "short_label", "applicable", "status", "linked_risks", "reason"])
    for line in ROWS.strip().splitlines():
        number, label, applicable, risks, reason = [part.strip() for part in line.split("|")]
        status = "Excluded" if applicable == "No" else "Partly in place" if number in PARTLY else "In place"
        writer.writerow([number, label, applicable, status, risks, reason])
