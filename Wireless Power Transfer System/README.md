
**EEA Winter Projects 2026–27 · Electrical Engineering Association, IIT Kanpur** \
Professor: Suvendu Samanta  
Mentors: Pari Singla, Shivanshu Jaiswara, Amartya Rao Ponugoti

Learn how electrical energy crosses an air gap with no wires: electromagnetic induction, resonant coupling, compensation networks and the power electronics around them. We model, simulate and analyse a WPT link, then compare it with the lab's hardware prototype.

This folder is open to everyone. If you are not enrolled in the project, you can still follow the lectures, read the notes and try the assignments on your own.

---

## Timeline (tentative)

| Date | Milestone |
| --- | --- |
| 2 Dec 2026 | EEA Repository Live |
| 4 Dec – 19 Dec | Classes 1–5: tools, induction, resonance, coupled resonators, simulation lab |
| 21 Dec 2026 | **Mid evaluation** |
| 23 Dec – 13 Jan | Classes 6–12: coil design, inverters, rectifiers, standards, lab prototype, sim vs experiment |
| 14 Jan 2027 | **Final deliverable** (report + simulation files) |
| 21 Jan 2027 | **End evaluation** (presentation + viva) |

Two lectures a week (Wednesday and Saturday) and one assignment a week.

## Folder structure

```
WPT/
├── README.md                  ← you are here
├── lectures/
│   ├── class-00-/             ← slides (PDF), notes
│   └── ...                    ← one folder per class, up to class-12
├── assignments/
│   ├── RollNo 
│       │──assignment_X          
│   └── ...                    ← week-02 to week-06
├── extra-reading/
│   └── README.md              ← papers, datasheets, articles (links)
└── final-project/
    └── <rollno>-<name>/       ← final report and simulation files
```

**Naming rules**

- Folders: lowercase, hyphens, no spaces: `class-03-resonance`, `week-02`, `240985-shivanshu-jaiswara`
- Files: `week02_ss_link.asc`, `week02_report.pdf`, never `final final (2).pdf`
- Do not upload LTspice `.raw` / `.log` files or anything larger than 25 MB

## Prerequisites

You do **not** need to know WPT already. You should be comfortable with:

- **Circuits:** Ohm's law, KVL, KCL, impedance of R, L and C
- **AC analysis:** complex numbers, phasors, RMS vs peak values
- **Physics:** magnetic flux, Faraday's and Lenz's laws (first-year electricity and magnetism)
- **Maths:** derivatives, integrals, basic complex algebra

Revise here if needed:

- [HyperPhysics: AC circuits and phasors](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/accircon.html)
- [HyperPhysics: Faraday's law](http://hyperphysics.phy-astr.gsu.edu/hbase/electric/farlaw.html)
- [MIT OCW 8.02 Electricity and Magnetism](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/)

## Software (all free for students)

| Tool | Used for | Download | Needed by |
| --- | --- | --- | --- |
| LTspice | Circuit simulation | [analog.com](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Class 1 |
| Git | Version control | [git-scm.com](https://git-scm.com/downloads) | Class 1 |
| GitHub account | Forks and pull requests | [github.com/signup](https://github.com/signup) | Class 1 |
| GitHub Desktop *(optional)* | Git without the command line | [desktop.github.com](https://desktop.github.com/) | Class 1 |
| MATLAB + Simulink + Simscape Electrical | Power-electronics models | [mathworks.com/downloads](https://www.mathworks.com/downloads/) (IITK licence) or [MATLAB Online](https://matlab.mathworks.com/) | Class 5 |
| FEMM *(optional, Windows)* | Magnetic field / coil design | [femm.info](https://www.femm.info/wiki/Download) | Class 6 |
| Falstad *(browser)* | Quick circuit intuition | [falstad.com/circuit](https://www.falstad.com/circuit/) | Any time |

## How to submit work (fork → branch → pull request)

Follow steps as given in the official Whatsapp group.

## Resources

### Start here
- [Wikipedia: Wireless power transfer](https://en.wikipedia.org/wiki/Wireless_power_transfer) and [Inductive charging](https://en.wikipedia.org/wiki/Inductive_charging): overview and history
- Kurs et al., "Wireless Power Transfer via Strongly Coupled Magnetic Resonances", *Science* 317, 83 (2007): [doi:10.1126/science.1143254](https://doi.org/10.1126/science.1143254). The MIT experiment that lit a 60 W bulb 2 m away.
- Covic and Boys, "Inductive Power Transfer", *Proc. IEEE* (2013): [doi:10.1109/JPROC.2013.2244536](https://doi.org/10.1109/JPROC.2013.2244536). The best single review of the field.

### Books
- Rim and Mi, *Wireless Power Transfer for Electric Vehicles and Mobile Devices*, Wiley-IEEE Press, 2017
- Mohan, Undeland and Robbins, *Power Electronics: Converters, Applications and Design*, Wiley (inverters, rectifiers)
- Griffiths, *Introduction to Electrodynamics*, Ch. 7 (induction and inductance)

### Standards and real hardware
- [Wireless Power Consortium (Qi)](https://www.wirelesspowerconsortium.com/): phone-charging standard
- SAE J2954: EV wireless charging at 85 kHz (search for a summary; the full standard is paid)
- [TI BQ51013B](https://www.ti.com/product/BQ51013B): a real Qi receiver chip; its datasheet explains rectification, regulation and talk-back

### Software tutorials
- LTspice: built-in Help (F1) for `.ac`, `.tran`, `.step`, `.meas`
- [MATLAB Academy](https://matlabacademy.mathworks.com/): MATLAB, Simulink and Simscape Onramp (free, 2–3 h each)
- [Pro Git book](https://git-scm.com/book) and [GitHub Skills](https://skills.github.com/): forks, branches and pull requests
- [FEMM documentation](https://www.femm.info/wiki/Documentation/): axisymmetric magnetics tutorial

### Lecture videos
- [NPTEL](https://nptel.ac.in/): search "Power Electronics" for full lecture courses

## Mentors

| Name | Contact |
| --- | --- |
| Pari Singla | +91 70093 08600 |
| Shivanshu Jaiswara | +91 91187 41371 |
| Amartya Rao Ponugoti | +91 81792 41919 |

Questions? Ask in the project WhatsApp group first, so everyone benefits from the answer.
