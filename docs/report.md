# Who decides? Dynamics of the Python PEP process

Snapshot analysed: python/peps at commit
`af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`<!-- n:pinned.commit -->
([permalink](https://github.com/python/peps/tree/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58)).
Every number in this report comes from `uv run pep-analysis all` (see `output/numbers.json`
and `output/tables/`) and is checked by `uv run pep-analysis verify-report`.

## Contents

- [Part 1: Stakeholder map](#part-1-stakeholder-map)
- [Part 2: The process in data](#part-2-the-process-in-data):
  [method](#20-method-and-definitions), [outcomes](#21-outcomes), [time](#22-time-to-a-decision),
  [participation](#23-participation), [change over time](#24-change-over-time-at-the-process-change-points),
  [cleaning](#25-data-cleaning), [spot-checks](#26-hand-spot-checks),
  [numbers we trust least](#27-numbers-we-trust-least-and-why)
- [Part 3: Tracing one change](#part-3-tracing-one-change) (PEP 618)
- [Part 4: Interpretation](#part-4-interpretation): [power](#41-where-decision-making-power-actually-sits),
  [openness](#42-how-open-the-process-is-in-practice), [bottlenecks](#43-where-the-bottlenecks-are),
  [why it changed](#44-why-the-process-changed-when-it-did-and-whether-the-data-moved-as-intended),
  [threats to validity](#45-threats-to-validity), [summary](#46-summary)

## Part 1: Stakeholder map

All statements in this part are taken from the project's own documents **as they were at the pinned
commit `af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`** (2026-11-23) of
[python/peps](https://github.com/python/peps/tree/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58), plus a
small number of external pages that are listed in `docs/links.md`. Files were read with
`git show af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58:<path>`, never from the working tree. Line
anchors refer to the plain-text view (`?plain=1`) of the file at that commit.

Short names used below for the main sources:

| Short name | Document at the pinned commit |
|---|---|
| PEP 1 | [PEP 1 – PEP Purpose and Guidelines](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst) (Status: Active, Type: Process) |
| PEP 13 | [PEP 13 – Python Language Governance](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst) (Active, Process) |
| PEP 729 | [PEP 729 – Typing governance process](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst) (Active, Process) |
| PEP 772 | [PEP 772 – Packaging Council governance process](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst) (Accepted, Process; Resolution 16-Apr-2026) |
| PEP 8016 | [PEP 8016 – The Steering Council Model](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8016.rst) (Accepted, Informational) |

### 1.1 What a PEP is, and the three PEP types

A PEP is "a design document providing information to the Python community, or describing a new
feature for Python or its processes or environment", and PEPs are meant to be "the primary
mechanisms for proposing major new features, for collecting community input on an issue, and for
documenting the design decisions that have gone into Python"
([PEP 1, *What is a PEP?*, L11-L24](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L11-L24)).
Not every change needs one: "Most enhancements and bug fixes don't need a PEP and can be submitted
directly to the Python issue tracker"
([PEP 1, *Start with an idea for Python*, L120-L130](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L120-L130)).

PEP 1 defines exactly three types
([PEP 1, *PEP Types*, L46-L73](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L46-L73)):

| Type | Documented meaning |
|---|---|
| **Standards Track** | "describes a new feature or implementation for Python". It may also describe an interoperability standard supported outside the standard library first. Consists of a design document and a reference implementation ([L263-L267](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L263-L267)). |
| **Informational** | "describes a Python design issue, or provides general guidelines or information ... but does not propose a new feature". Users and implementers "are free to ignore" them. |
| **Process** | "describes a process surrounding Python, or proposes a change to (or an event in) a process". Unlike Informational PEPs, "users are typically not free to ignore them". "Any meta-PEP is also considered a Process PEP." |

The build tooling at the same commit enforces the same three values and adds a rule: `Active`
status is only allowed for Process and Informational PEPs
([`pep_sphinx_extensions/pep_zero_generator/constants.py`, L34-L41](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L34-L41)).
An optional `Topic` header (`Governance | Packaging | Release | Typing`) groups PEPs by theme
(PEP 1, *PEP Header Preamble*, [L638](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L638) and [L693-L695](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L693-L695)).

### 1.2 Who may propose a change

**Formally, anyone.** PEP 1 addresses the reader as a potential author ("You, the PEP author, fork
the PEP repository ...",
[PEP 1, *Submitting a PEP*, L192-L210](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L192-L210))
and puts no membership condition on being an author. Every PEP "must have a champion" (also called
the Author) who writes it, "shepherds the discussions in the appropriate forums, and attempts to
build community consensus"
([PEP 1, *Start with an idea for Python*, L132-L139](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L132-L139)).
Before a PEP exists, the idea should be vetted in public. The recommended place is the Ideas
category of the Python Discourse, or the Typing or Packaging categories for those topics
([L135-L157](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L135-L157)).
The Developer's Guide page on language changes gives the same advice and says plainly that "most
proposed changes to Python are rejected" (devguide, [*Changing Python*](https://devguide.python.org/developer-workflow/lang-changes/)).

**In practice, an author needs a sponsor.** "Following the above initial discussion, a *sponsor*
must be found for the PEP." If no co-author qualifies as a sponsor, the authors "will need to find
a sponsor"
([PEP 1, *Finding a sponsor*, L160-L180](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L160-L180)).
At the pinned commit, the people approved as sponsors are:

- members of the Python core team;
- members of the GitHub "PEP editors" team;
- members of the Typing Council (PEP 729);
- members of the Packaging Council (PEP 772);
- people appointed by the Steering or Packaging Councils.

When a PEP editor checks a new PEP, the first item on the checklist is to make sure that a core
developer is among the PEP's authors, or that a core developer is its sponsor, or that it has "a
sponsor specifically approved for this PEP by the Steering Council"
([PEP 1, *PEP Editor Responsibilities & Workflow*, L786-L790](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L786-L790)).
The `Sponsor:` header "should be left out" when one of the authors is a core developer
([L671-L674](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L671-L674)).
Note that this editor checklist was not updated with the list in *Finding a sponsor*: it does not
mention PEP editors or council members as sponsors. This small inconsistency exists inside PEP 1 at
the pinned commit.

The sponsor rule is relatively recent. It was introduced on 2019-03-04 and widened several times
after that (see the process-change timeline in [`docs/process-changes.md`](process-changes.md)). Write access also matters in practice.
Developers with write access to the repository "may claim PEP numbers directly by creating and
committing a new PEP", while everyone else goes through a pull request reviewed by the editors
([L247-L255](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L247-L255)).

### 1.3 Who supports or champions a proposal

- **Author / champion (and co-authors).** They write the PEP, run the discussion, build consensus,
  record dissent ("The PEP author is responsible for building consensus within the community and
  documenting dissenting opinions",
  [L22-L24](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L22-L24)),
  collect feedback before asking for review
  ([L311-L318](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L311-L318)),
  and decide when the PEP is ready for resolution
  ([L334-L339](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L334-L339)).
  Only the author can withdraw a PEP ("the PEP author themselves has decided that the PEP is
  actually a bad idea",
  [L440-L444](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L440-L444)).
  Ownership can be transferred to a new champion
  ([PEP 1, *Transferring PEP Ownership*, L751-L772](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L751-L772)).
- **Sponsor.** The sponsor's job "is to provide guidance to the PEP author to help them through the
  logistics of the PEP process (somewhat acting like a mentor)". Being a sponsor "does **not**
  disqualify that person from becoming a co-author or PEP-Delegate later on"
  ([L176-L180](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L176-L180)).
  The sponsor (or the core-developer co-authors) decides when the draft is ready for submission
  ([L186-L190](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L186-L190)),
  may choose the discussion venue
  ([L279](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279-L297)),
  and must be notified when someone offers to act as PEP-Delegate
  ([L365-L368](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L368)).
  Sponsors with write access are added to `.github/CODEOWNERS`
  ([L205-L208](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L205-L208);
  the [CODEOWNERS file](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/.github/CODEOWNERS)
  begins "The authors and sponsors of PEPs").
- **PEP editors: an editorial role with no decision power.** Editors manage "the administrative
  and editorial aspects of the PEP workflow (e.g. assigning PEP numbers and changing their status)".
  Editorship is "by invitation of the current editors"
  ([PEP 1, *PEP Editors*, L106-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L106-L117)).
  They review new PEPs for structure, soundness, title, language and markup, and the text adds
  that "the editors do not consider whether they seem likely to be accepted"
  ([L212-L233](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L212-L233)).
  Editorial approval "is *not* the same as accepting your PEP!"
  ([L237-L239](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L237-L239)).
  The section closes with: "PEP editors don't pass judgment on PEPs. They merely do the
  administrative and editorial part"
  ([L844-L845](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L844-L845)).
  Editors do have a gatekeeping power over *publication* but not over *acceptance*. They "reserve
  the right to reject PEP proposals if they appear too unfocused or too broad"
  ([L128-L130](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L128-L130)),
  and they "will not unreasonably deny publication". Even here, "the Steering Council ... [is] the
  final arbiter of a draft's PEP-ability"
  ([L241-L245](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L241-L245)).
  Editors can also mark a stalled PEP as Deferred and move it back to Draft
  ([L435-L438](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L435-L438)).
  They also settle ownership transfers when the original author does not respond
  ([L766-L772](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L766-L772)).
- **Typing Council (advisory for typing PEPs).** "For PEPs related to the Python type system, the
  Typing Council (PEP 729) provides a recommendation to the Steering Council"
  ([PEP 1, *PEP Review & Resolution*, L352-L355](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L352-L355);
  [PEP 729, *Relationship with the Steering Council*, L213-L224](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L213-L224)).

### 1.4 Who decides, and where that authority comes from

**Today: the Steering Council (SC).** "The final authority for PEP approval is the Steering
Council"
([PEP 1, *PEP Review & Resolution*, L346](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L351)).
Content review and acceptance "is ultimately the responsibility of the Steering Council", and the
authors start that review by opening a Steering Council issue
([L334-L339](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L334-L339)).
The SC may also start a review itself
([L341-L344](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L341-L344)).
The acceptance criteria are intentionally circular: a proposal must be "pythonic", which "may be
defined as whatever is acceptable to the Steering Council"
([L402-L410](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L402-L410)).

*Source of the SC's authority.* PEP 1 says the SC's "design authority derives from their election
by the currently active core developers"
([PEP 1, *Python's BDFL*, L95-L103](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L95-L103)).
PEP 13 is the constitution:

- The SC is "a 5-person committee"
  ([PEP 13, *Composition*, L43-L46](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L43-L46)).
  Its powers include "Accept or reject PEPs" and "Delegate parts of their authority to other
  subcommittees or processes". It should "use these powers as little as possible" and prefer "to
  define a standard process for PEP decision making" over ruling on individual PEPs. It decides by
  strict majority of non-abstaining members
  ([PEP 13, *Powers*, L67-L95](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L67-L95)).
- It is elected by the core team. Candidates are nominated by a core team member, and core team
  members score candidates in a Multi-winner Bloc STAR vote
  ([PEP 13, *Electing the council*, L98-L124](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L98-L124)).
  A new council is elected "after each feature release"
  ([*Term*, L127-L132](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L127-L132)).
  At most two members may work for the same employer
  ([*Conflicts of interest*, L149-L166](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L149-L166)).
  The core team can remove the SC by a two-thirds vote of no confidence
  ([L186-L206](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L186-L206)).
- The **core team** is therefore the ultimate source of authority. Its members vote "to nominate new
  team members and to elect the steering council"
  ([*Prerogatives*, L233-L237](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L233-L237)).
  Membership requires a two-thirds core team vote that is not vetoed by the SC
  ([*Membership*, L240-L300](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L240-L300)).
  Only the core team can change PEP 13, by a two-thirds vote
  ([*Changing this document*, L303-L311](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L303-L311)).

*How this authority was created.* PEP 13 records that Python's creator "served as its Benevolent
Dictator for Life (BDFL) from inception until July 2018, when he stepped down". The core developers
then voted between the 801x governance proposals (process in PEP 8000/8001), and PEP 8016 was
selected and became the initial text of PEP 13
([PEP 13, *History – Creation of this document*, L317-L337](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L317-L337)).
PEP 8016 "was accepted by a core developer vote described in PEP 8001 on Monday, December 17, 2018"
([PEP 8016, *PEP Acceptance*, L31-L35](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8016.rst?plain=1#L31-L35)).
The vote window was 1–16 December 2018
([PEP 8001, L83-L85](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8001.rst?plain=1#L83-L85)).
The first council was elected in a vote that closed on 4 February 2019
([PEP 8100, *Schedule*, L35-L39](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-8100.rst?plain=1#L35-L39)).
Elections since then are listed in PEP 13
([*History of council elections*, L340-L351](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L340-L351)).

**Historically: the BDFL.** Until July 2018, "all design authority ultimately derived from" the
BDFL
([PEP 1, L95-L103](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L95-L103)).
The version of PEP 1 in force just before the transition (commit
[`307dda38`](https://github.com/python/peps/blob/307dda38d4e7a5760dd4979ae9978a4eb1e70589/pep-0001.txt),
2018-07-08, a deliberately historical version; the commit is an ancestor of the pinned commit) said: "The final authority for PEP approval is the BDFL". It also said final acceptance
"must be requested of the BDFL, usually via an email to the python-dev mailing list". The BDFL's
own resignation message says he would "not appoint a successor" and left it to the committers to
"figure it out" ([python-committers, 2018-07-12](https://mail.python.org/pipermail/python-committers/2018-July/005664.html)).

**Delegation: PEP-Delegates (formerly BDFL-Delegates).** Any core developer may offer to be the
PEP-Delegate for a PEP by notifying the SC. "If the Steering Council approves their offer, the
PEP-Delegate will then have the authority to approve or reject that PEP"
([PEP 1, L346-L351](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L351)).
The SC "will generally approve such self-nominations by default" but can decline them, for example
because of a conflict of interest. If no volunteer comes forward, the SC looks for one; if none is
found, the PEP is Deferred. If a delegate is asked to step down, any earlier acceptance or rejection
is overruled and the PEP returns to Draft
([L365-L394](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L394)).
The name "BDFL-Delegate is a deprecated alias for PEP-Delegate"
([L357-L363](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L357-L363)).
The delegate is recorded in the optional `PEP-Delegate:` header
([L676-L678](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L676-L678)).

**Standing delegations and specialised councils.**

- *Packaging.* PEP 609 (PyPA governance) states that the SC "has the final say" on packaging
  interoperability specifications. It expected the SC to delegate, and notes that in June 2020
  the SC had "standing delegations" for packaging
  ([PEP 609, *Specifications*, L164-L177](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0609.rst?plain=1#L164-L177)).
  PEP 772 creates a five-member, PSF-member-elected **Packaging Council**. It "gains its authority
  over packaging matters via delegation from the Python Steering Council", which "is expected to
  formally issue a standing delegation to the Packaging Council for PEPs related to Python
  packaging, superseding the existing individual standing delegations". If the Packaging Council
  cannot decide, it can refer the matter to the SC, "whose decision on the matter will be binding"
  ([PEP 772, *Responsibilities* and *Delegations*, L155-L193](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L155-L193)).
  PEP 772 is `Accepted` with Resolution 16-Apr-2026
  ([header, L1-L17](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L1-L17)).
  The SC's public *Standing Delegations* page lists packaging PEPs as delegated to the Packaging
  Council ([*Standing Delegations*](https://github.com/python/steering-council/blob/ce5245d70158de6b1061ce093f30e5431ec7d1dc/process/standing-delegations.md), an unversioned page, linked at its latest commit).
- *Typing.* The **Typing Council** (3–5 members, initially appointed, "accountable to the Steering
  Council") gives "written opinions and recommendations" on typing PEPs. The SC "would continue to
  decide on typing-related PEPs" but "could also choose to delegate decisions on some PEPs to the
  Typing Council"
  ([PEP 729, *Operations and process* and *Relationship with the Steering Council*, L156-L224](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L156-L224)).
  PEP 729 has Resolution 20-Nov-2023.
- *Other SC sub-bodies* (C API Working Group,
  [PEP 731](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0731.rst);
  Documentation Editorial Board,
  [PEP 732](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0732.rst))
  exist at the pinned commit. According to the SC's Standing Delegations page, they hold no
  standing *PEP* delegation.

PEP 1 requires the SC to keep "sufficient public records" of standing delegations
([L396-L400](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L396-L400)).

### 1.5 Where discussion happens and who takes part

- **Before the PEP exists:** the Ideas category on discuss.python.org, or the Typing or Packaging
  categories
  ([PEP 1, L135-L139](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L135-L139)).
- **After a number is assigned:** a single canonical public thread, linked from the now-required
  `Discussions-To` header. The venue must be on-topic, publicly readable "so that all interested
  parties can participate", and subject to the Python Community Code of Conduct. "The PEPs category
  of the Python Discourse is the preferred choice for most new PEPs, whereas historically the
  Python-Dev mailing list was commonly used." If another venue is used, an announcement must be
  posted in the PEPs category
  ([PEP 1, *Discussing a PEP*, L270-L309](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L270-L309)).
  Substantive issues belong on that thread, "as opposed to private channels, GitHub pull request
  reviews or unrelated venues". Feedback there is "a critical part of what the Steering Council or
  PEP-Delegate will consider"
  ([L320-L328](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L320-L328)).
- **Decision announcements:** pronouncements are posted to the PEPs category on Discourse unless
  the SC approves otherwise
  ([L412-L414](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L412-L414)).
  The PEP's `Resolution` header links to the decision post
  ([L446-L449](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L446-L449)).
- **Editorial work:** GitHub issues and pull requests on python/peps, with `@python/pep-editors`
  as the contact point
  ([L114-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L114-L117),
  [L737-L748](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L737-L748)).
  Requests for a decision go to the Steering Council issue tracker, and requests for a typing
  recommendation go to the Typing Council tracker
  ([L337-L339](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L337-L339), [L352-L355](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L352-L355)).
- **Venues over time** (details and evidence in [`docs/process-changes.md`](process-changes.md)): python-list
  and python-dev (2000 onward), python-ideas (first named in PEP 1 on 2010-03-05, [`12ff0d6e`](https://github.com/python/peps/commit/12ff0d6e7289ef7a79cfd0426a23d0c57fc45862)), SIG lists such as
  distutils-sig for packaging (written into PEP 1 on 2013-04-07). Then discuss.python.org, first as
  an option (2022-02-22) and then as the preferred venue (2022-09-20, after the SC decided to switch
  from python-dev to Discourse). The Developer's Guide now states that python-dev and python-ideas
  are "superseded" by Discourse categories (devguide, [*Communication channels*](https://devguide.python.org/developer-workflow/communication-channels/)).

**Who takes part.** Participation is open to anyone who follows the Code of Conduct. PEP 1 names
as "the typical primary audience" "the core developers of the CPython reference interpreter and
their elected Steering Council, as well as developers of other implementations"
([PEP 1, *PEP Audience*, L33-L43](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L33-L43)).
PEP-Delegates "are also expected to take the advice and perspectives of other core developers into
account"
([L369-L371](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L369-L371)).
Authors may collect documented support from "important projects in the Python ecosystem", and the
editors check that such claims come with "some direct indication from the project"
([L511-L517](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L511-L517),
[L808-L811](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L808-L811)).

### 1.6 Who implements accepted changes

Standards Track PEPs consist of "a design document and a reference implementation", and at least a
prototype should be "co-developed with the PEP"
([PEP 1, L263-L267](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L263-L267)).
After acceptance, "the reference implementation must be completed". When it is "complete and
incorporated into the main source code repository, the status will be changed to 'Final'"
([L416-L418](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418)).
The final implementation "must include test code and documentation"
([*Reference Implementation*, L554-L564](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L554-L564)).
PEP 1 does not assign implementation to one role. In practice the work is done by the PEP authors
and other contributors, and it is merged into CPython by core team members. Core team members have
"authority over the Python Project infrastructure, including ... the Python GitHub organization and
repositories"
([PEP 13, *Role*, L212-L230](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L212-L230)),
and inactive members lose "commit access"
([L291-L293](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L291-L293)).
The "Mark a PEP as Final" pull request template asks that the "Final implementation has been merged
(including tests and docs)" and that the PEP "matches the final implementation"
([template](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/.github/PULL_REQUEST_TEMPLATE/Mark%20a%20PEP%20as%20Final.md)).
Release managers ship the change in a Python release
([PEP 101, *Abstract* and *Things You'll Need*, L13-L32](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0101.rst?plain=1#L13-L32)).
Long-term documentation lives outside the PEP: the Language Reference, the Library Reference, or
the PyPA specifications
([*PEP Maintenance*, L474-L482](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L474-L482)).
Packaging and typing standards also have tool implementers outside CPython, for example type
checkers and PyPA tools
([PEP 729, L253-L256](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L253-L256);
[PEP 772, L110-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L110-L117)).

### 1.7 Who is affected without a formal role

- **Python users and programmers.** Process PEPs are ones "users are typically not free to ignore"
  ([PEP 1, L64-L73](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L64-L73)).
  Each PEP must contain a *Backwards Compatibility* section, and a PEP without one "may be rejected
  outright"
  ([L534-L539](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L534-L539)).
  PEP 387 exists so that the team does not "break this existing 3rd party code", and it hopes that
  "users of the affected API will pipe up to comment"
  (PEP 387, [L21-L35](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst?plain=1#L21-L35), [L145-L156](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst?plain=1#L145-L156)).
- **Educators and learners.** PEPs that add features should explain "how to teach users, new and
  experienced"
  ([*How to Teach This*, L545-L552](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L545-L552)).
- **Other Python implementations.** The specification must allow "competing, interoperable
  implementations for at least the current major Python platforms (CPython, Jython, IronPython,
  PyPy)"
  ([L519-L523](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L519-L523)).
  Developers of these implementations are also part of the "primary audience" (§1.5).
- **Library and tool maintainers, packagers and index operators.** PEP 772 names "packagers, package
  consumers, tool developers, PyPI, and other index maintainers"
  ([PEP 772, *Expectations*, L110-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L110-L117)).
  For typing, type-checker maintainers are affected, and PEP 729 was endorsed by them
  ([PEP 729, *Endorsements*, L113-L119](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L113-L119)).
- **Redistributors.** For example, PEP 453 "strongly recommends that CPython redistributors and
  other Python implementations ensure that `pip` is available by default"
  ([PEP 453, L299-L301](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0453.rst?plain=1#L299-L301)).
- **The community at large.** Core team members act "on behalf of the community and all those who
  rely on Python"
  ([PEP 13, L220-L222](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L220-L222)).
  Users have no vote in SC elections (only core team members vote,
  [PEP 13, L107-L108](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L107-L108)).
  However, PSF voting members can opt in as electors of the Packaging Council
  ([PEP 772, L203-L212](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L203-L212)).

### 1.8 Lifecycle: statuses, meanings and transitions

**The status values.** The PEP 1 header specification at the pinned commit allows exactly nine
values: `Draft | Active | Accepted | Provisional | Deferred | Rejected | Withdrawn | Final |
Superseded`
([PEP 1, *PEP Header Preamble*, L635-L636](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L635-L636)).
The renderer uses the same nine values
([`constants.py`, L3-L24](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L3-L24)).
A tenth string, **`April Fool!`**, is *not* a PEP 1 status. The tooling treats it as a "special
status" that maps to Rejected ("See PEP 401 :)",
[`constants.py`, L25-L28](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_zero_generator/constants.py#L25-L28)),
and it is used only by the joke
[PEP 401](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0401.rst)
at the pinned commit (`git grep -l "^Status: April Fool"` returns only `peps/pep-0401.rst`).

| Status | Meaning in PEP 1 (pinned commit) | One-line gloss rendered on peps.python.org ([`pep_headers.py`, L25-L35](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/pep_sphinx_extensions/pep_processor/transforms/pep_headers.py#L25-L35)) |
|---|---|---|
| **Draft** | Initial status entered by the author when submitting ([L201-L203](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L201-L203)). Drafts are "freely open for discussion and proposed modification" until submitted for resolution ([L737-L739](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L737-L739)). | "Proposal under active discussion and revision" |
| **Accepted** | Approved by the SC or PEP-Delegate. "Once a PEP has been accepted, the reference implementation must be completed" ([L416-L418](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418)). | "Normative proposal accepted for implementation" |
| **Provisional** | Short for "Provisionally Accepted": accepted for inclusion in the reference implementation, "but additional user feedback is needed before the full design can be considered 'Final'". It may still be Rejected or Withdrawn "even after the related changes have been included in a Python release". PEP 1 discourages relying on this status ([L420-L433](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L420-L433)). | "Provisionally accepted but additional feedback needed" |
| **Final** | Reference implementation "complete and incorporated into the main source code repository" ([L416-L418](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418)). After this the PEP is "a historical document rather than a living specification" ([L477-L482](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L477-L482)). | "Accepted and implementation complete, or no longer active" |
| **Deferred** | Assigned by "the PEP author or an editor ... when no progress is being made". An editor can move it back to Draft ([L435-L438](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L435-L438)). Also used when no PEP-Delegate can be found ([L383-L387](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L383-L387)). | "Inactive draft that may be taken up again at a later time" |
| **Rejected** | "Perhaps after all is said and done it was not a good idea. It is still important to have a record of this fact" ([L440-L442](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L440-L442)). This is a decision by the SC or PEP-Delegate. | "Formally declined and will not be accepted" |
| **Withdrawn** | "The PEP author themselves has decided that the PEP is actually a bad idea, or has accepted that a competing proposal is a better alternative" ([L442-L444](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L442-L444)). This is the author's decision, not the decision-makers'. | "Removed from consideration by sponsor or authors" |
| **Superseded** | "Superseded by a different PEP, rendering the original obsolete. This is intended for Informational PEPs" ([L451-L453](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L451-L453)). Linked through `Superseded-By` / `Replaces` headers ([L714-L718](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L714-L718)). | "Replaced by another succeeding PEP" |
| **Active** | For "Some Informational and Process PEPs ... if they are never meant to be completed. E.g. PEP 1" ([L470-L471](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L470-L471)). They may be updated over time ([L489-L492](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L489-L492)). Tooling allows it only for Process and Informational PEPs. | "Currently valid informational guidance, or an in-use process" |

When a PEP is Accepted, Rejected or Withdrawn, "at the very least the Resolution header should be
added with a direct link to the relevant post making a decision on the PEP"
([L446-L449](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L446-L449)).
PEP 1 also says the Resolution header "is required for Standards Track PEPs only"
([L680-L683](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L680-L683)).
These two passages are not fully consistent with each other.

**Allowed transitions.** PEP 1 says "The possible paths of the status of PEPs are as follows" and
then embeds an image
([L455-L459](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L455-L459)),
[`peps/pep-0001/process_flow.svg`](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001/process_flow.svg).
I extracted the arrows from that SVG by matching each arrow's start and end points to the nearest
labelled box (method in `docs/worklog.md`). The diagram contains these 11 arrows: Draft→Accepted,
Draft→Provisional, Draft→Rejected, Draft→Withdrawn, Draft→Deferred, Deferred→Draft, Accepted→Final,
Provisional→Final, Provisional→Rejected, Provisional→Withdrawn, Final→Superseded. Active is a
stand-alone box with no arrows. The text adds three paths that are not drawn:

- Accepted → Rejected / Withdrawn: "While not shown in the diagram ... This will only occur if the
  implementation process reveals fundamental flaws". It is allowed only if the change has *not* been
  released
  ([L461-L468](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L461-L468)).
- Accepted / Rejected → Draft when a PEP-Delegate is asked to step down
  ([L392-L394](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L392-L394)).
- Deferred or Withdrawn PEPs "may be resurrected with major updates", although "it is often better to
  just propose a new one"
  ([L494-L495](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L494-L495)).
  The target status is not specified, so the diagram below does not draw it.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Draft : PR merged by PEP editors, number assigned
    Draft --> Accepted : SC or PEP-Delegate accepts
    Draft --> Provisional : SC or PEP-Delegate accepts provisionally
    Draft --> Rejected : SC or PEP-Delegate rejects
    Draft --> Withdrawn : author withdraws
    Draft --> Deferred : author or editor, no progress or no PEP-Delegate found
    Deferred --> Draft : PEP editor reassigns
    Accepted --> Final : reference implementation merged
    Provisional --> Final : design confirmed
    Provisional --> Rejected
    Provisional --> Withdrawn
    Final --> Superseded : replaced by a newer PEP
    Accepted --> Rejected : text only - flaw found, not yet released
    Accepted --> Withdrawn : text only - flaw found, not yet released
    Accepted --> Draft : text only - PEP-Delegate asked to step down
    Rejected --> Draft : text only - PEP-Delegate asked to step down
    state "Active (Informational or Process only, never completed)" as Active
    [*] --> Active
```

Edges labelled "text only" come from the prose of PEP 1, not from the diagram. The `[*] --> Active`
edge is my own simplification: PEP 1 does not say whether a PEP becomes Active straight from
submission or after passing through Draft.

**From idea to outcome, in order** (PEP 1, *PEP Workflow*): (1) the idea is vetted in public
(Discourse Ideas or a topic category) → (2) a sponsor is found → (3) the draft is submitted as a pull
request and reviewed by the editors for form, not merit → (4) the editors assign a number and merge
it as **Draft** → (5) a canonical discussion thread is opened and linked in `Discussions-To` →
(6) the authors (and sponsor) open an SC issue for review, and the Typing Council recommends first
for typing PEPs → (7) the SC or a PEP-Delegate pronounces: **Accepted / Provisional / Rejected**
(or the author **Withdraws**, or the PEP is **Deferred**) → (8) the `Resolution` link is added →
(9) the reference implementation is merged → **Final** → (10) the PEP may later be **Superseded**.

### 1.9 Stakeholder table

| Role | Who (at the pinned commit) | Powers / responsibilities | Source |
|---|---|---|---|
| Author / champion | Anyone. Listed in `Author:` | Writes the PEP, picks a venue (with the sponsor), builds consensus, records dissent, requests SC review, may withdraw | PEP 1 [L22-L24](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L22-L24), [L132-L139](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L132-L139), [L279](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279), [L334-L339](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L334-L339), [L442-L444](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L442-L444) |
| Sponsor | Core team, PEP editors, Typing Council or Packaging Council members, or people appointed by the SC or Packaging Council. Listed in `Sponsor:` (omitted if a core developer co-authors) | Mentors the author through the process, decides readiness for submission, may choose the venue. No decision power | [PEP 1 *Finding a sponsor* L160-L180; L671-L674](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L160-L180) |
| PEP editors | GitHub team `@python/pep-editors`, joined by invitation | Check form and soundness, assign numbers, merge, change status, can refuse unfocused or unsound drafts (SC is the final arbiter), may defer stalled PEPs, settle ownership transfers. "Don't pass judgment on PEPs" | PEP 1 [L106-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L106-L117), [L212-L245](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L212-L245), [L435-L438](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L435-L438), [L775-L845](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L775-L845) |
| Steering Council | 5 people elected by the core team after each feature release | Final authority to accept or reject PEPs; approves or declines PEP-Delegates; can start reviews; delegates authority; final arbiter of PEP-ability | PEP 1 [L79-L85](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L79-L85), [L331-L414](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L331-L414); [PEP 13 *Powers* L67-L95](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L67-L95) |
| PEP-Delegate (formerly BDFL-Delegate) | Usually a core developer who volunteers and is approved by the SC (others may be approached). Listed in `PEP-Delegate:` / `BDFL-Delegate:` | Accepts or rejects that single PEP; can be asked to step down, which reverts the decision to Draft | PEP 1 [L346-L394](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L394), [L676-L678](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L676-L678) |
| Core team (core developers) | Members voted in by a two-thirds core team vote, not vetoed by the SC | Elect the SC and can remove it by no-confidence vote; amend PEP 13; merge implementations; may sponsor PEPs or volunteer as PEP-Delegate | [PEP 13 L186-L311](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L186-L311); [PEP 1 L88-L92](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L88-L92) |
| Typing Council | 3–5 members, initially appointed, self-renewing, accountable to the SC | Recommends to the SC on typing PEPs; decides smaller type-system spec changes; may receive delegations; members may sponsor PEPs | [PEP 729 L156-L224](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0729.rst?plain=1#L156-L224); [PEP 1 L352-L355](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L352-L355) |
| Packaging Council | 5 members elected by opt-in PSF voting members (PEP 772, Accepted 16-Apr-2026) | Standing delegation from the SC for packaging PEPs (replacing individual delegates); can refer matters to the SC; members and their appointees may sponsor PEPs | [PEP 772 L135-L231](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L135-L231); [PEP 1 L172-L174](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L172-L174) |
| BDFL (historical, until July 2018) | Python's creator | Previously the final authority on all PEPs; the source of all delegated design authority | [PEP 1 L95-L103](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L95-L103); [PEP 13 L317-L323](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L317-L323) |
| Implementers / contributors | PEP authors and other contributors; merged by core team members | Build the reference implementation, tests and docs; their merge triggers Final | PEP 1 [L263-L267](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L263-L267), [L416-L418](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418), [L554-L564](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L554-L564) |
| Release managers | Role described in PEP 101 | Ship the merged change in a release | [PEP 101 L13-L32](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0101.rst?plain=1#L13-L32) |
| Discussion participants | Anyone, under the Code of Conduct | Give feedback on the canonical thread, which is "a critical part" of what the decision-maker considers. No vote | [PEP 1 L279-L328](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L279-L328) |
| Affected parties without a formal role | Users, library and tool maintainers, other implementations, redistributors, educators | Protected indirectly through required Backwards Compatibility and How to Teach This sections, PEP 387, and endorsement checks | [PEP 1 L511-L552](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L511-L552); [PEP 387](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0387.rst); [PEP 772 L110-L117](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0772.rst?plain=1#L110-L117) |

### 1.10 What the documents alone suggest (to be tested in Part 2)

- Formal openness ("anyone may author") is narrowed in practice by the sponsor requirement
  (since 2019) and by the need to keep a long public discussion going.
- Editors are explicitly kept out of merit decisions. All decision power flows from the core team
  through the SC, which may delegate it per PEP or per domain (packaging, typing).
- Status labels separate *who* said no: **Rejected** is a decision-maker outcome, **Withdrawn** is
  an author outcome, and **Deferred** is a stall. Part 2 counts them separately for this reason.

## Part 2: The process in data

Every number in this part is produced by `uv run pep-analysis all` and is followed in the Markdown
source by an invisible comment naming its key in `output/numbers.json`; tables are copies of
`output/tables/*.md`. `uv run pep-analysis verify-report` fails if any of them differs from the
output. Charts are written to `output/charts/` by the same run. They are generated files and are
not committed, so they are referenced by path below rather than embedded.

### 2.0 Method and definitions

**What is read, and how.** The pipeline (`src/pep_analysis/`) clones python/peps into `data/peps`
and checks that the pinned commit `af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58` exists. It never
reads the working tree:

- *Current state.* The file list comes from `git ls-tree -r <PINNED>` and each PEP's header block
  from `git show <PINNED>:peps/pep-NNNN.rst`. Fields used: `Status`, `Type`, `Created`, `Author`,
  `Sponsor`, `PEP-Delegate`/`BDFL-Delegate`, `Discussions-To`, `Post-History`, `Resolution`.
- *History.* One `git log <PINNED> --topo-order --raw -M` pass lists every commit up to the pinned
  commit with its renames; each PEP's lineage is followed across the `.txt`→`.rst` renames and the
  2023 move into `peps/` (see the process-change timeline in
  [`docs/process-changes.md`](process-changes.md), row 10). Every historic version of each PEP is
  read with `git cat-file --batch`, so the status at every commit is known.

**Definitions.**

- *Decided PEP.* Current status Accepted, Provisional or Final ("yes"), or Rejected or Withdrawn
  ("no"). Draft (open), Deferred (paused), Active (living documents) and Superseded (replaced after
  an earlier answer) are not in the denominator of the "no" rate; §2.1 shows a variant that counts
  Deferred as "not yes".
- *Decision date.* The first commit of the final run of the current status in the PEP's history,
  with Accepted, Provisional and Final treated as one run (so the decision is the acceptance, not
  the later move to Final). The date is the committer's calendar date in the time zone git
  recorded. It is the date the decision reached the repository, not the date it was announced;
  §2.7 measures the gap.
- *Time to decision.* Days from the `Created` header to the decision date. Variants: from the
  file's first commit; Standards Track only; without PEPs whose final status was set in a batch
  commit; and, for the few PEPs that carry one, from `Created` to the date in `Resolution`.
- *Eras by decision date* (outcomes and time). BDFL era before 2018-07-12; interregnum from
  2018-07-12 (the BDFL's resignation) to 2019-02-03; Steering Council (SC) era from 2019-02-04
  (first council elected). Sources: [§1.4](#14-who-decides-and-where-that-authority-comes-from)
  and process-change rows 12 and 15.
- *Splits by `Created` date* (participation and venue, because these rules apply when a PEP is
  submitted): before/after the sponsor requirement of 2019-03-04 (row 16); before/after
  `Discussions-To` became required (2022-02-22, row 19) and Discourse became the official venue
  (2022-09-20, row 20). A three-era split by `Created` is also reported.
- *People.* `Author`, `Sponsor` and delegate headers are split into people; e-mail addresses are
  used only to merge spellings of the same person and are never written to any output. An
  *author credit* is one person on one PEP. A *debut PEP* is a PEP with at least one author who
  has no earlier PEP (by `Created`, then number).

<!-- table:eras -->
| Era | Label | From (inclusive) | To (exclusive) |
|---|---|---|---|
| bdfl | BDFL era |  | 2018-07-12 |
| interregnum | BDFL steps down | 2018-07-12 | 2019-02-04 |
| steering_council | First Steering Council | 2019-02-04 |  |
<!-- /table -->

**Denominators.** The tree holds 748<!-- n:corpus.pep_files --> PEP files. One joke PEP with the
non-PEP-1 status `April Fool!` is excluded, leaving
747<!-- n:corpus.analysed --> analysed PEPs, of which 593<!-- n:outcomes.all.decided --> are
decided. Each table states its own `n`; the exclusions behind every difference are listed in
§2.5.

### 2.1 Outcomes

<!-- table:outcomes_by_status -->
| Status | PEPs | % of PEPs |
|---|---:|---:|
| Final | 375 | 50.2 |
| Accepted | 12 | 1.6 |
| Provisional | 1 | 0.1 |
| Active | 38 | 5.1 |
| Rejected | 131 | 17.5 |
| Withdrawn | 74 | 9.9 |
| Deferred | 35 | 4.7 |
| Superseded | 25 | 3.3 |
| Draft | 56 | 7.5 |
| Total | 747 | 100 |
<!-- /table -->

<!-- table:outcomes_by_type -->
| Status | Standards Track | Informational | Process | All |
|---|---:|---:|---:|---:|
| Final | 308 | 51 | 16 | 375 |
| Accepted | 10 | 1 | 1 | 12 |
| Provisional | 1 | 0 | 0 | 1 |
| Active | 0 | 19 | 19 | 38 |
| Rejected | 116 | 12 | 3 | 131 |
| Withdrawn | 54 | 11 | 9 | 74 |
| Deferred | 32 | 2 | 1 | 35 |
| Superseded | 16 | 6 | 3 | 25 |
| Draft | 52 | 4 | 0 | 56 |
| Total | 589 | 106 | 52 | 747 |
<!-- /table -->

Chart: `output/charts/outcomes.png` (PEPs per current status; generated by the run).

Half of all PEPs end as Final (50.2%<!-- n:outcomes.pct.Final -->). The two ways of saying "no"
are kept apart because they have different owners ([§1.8](#18-lifecycle-statuses-meanings-and-transitions)):
**Rejected** is a decision by the SC, the BDFL or a delegate, **Withdrawn** is the author's choice.
Of the 593<!-- n:outcomes.all.decided --> decided PEPs,
131<!-- n:outcomes.all.rejected --> were rejected
(22.1%<!-- n:outcomes.all.rejected_pct -->) and 74<!-- n:outcomes.all.withdrawn --> withdrawn
(12.5%<!-- n:outcomes.all.withdrawn_pct -->), so the answer is "no" for
34.6%<!-- n:outcomes.all.no_pct --> of decided proposals. Deferred PEPs are a third, silent kind of
"no": counting the 35<!-- n:outcomes.count.Deferred --> Deferred PEPs as "not yes" raises the share
to 38.2%<!-- n:outcomes.all_with_deferred.not_yes_pct --> of
628<!-- n:outcomes.all_with_deferred.decided -->.

PEPs that are still open have been waiting a long time. Age is counted from `Created` to the
pinned commit's date:

<!-- table:open_ages -->
| Status | n | Median age (days) | Q1 | Q3 |
|---|---:|---:|---:|---:|
| Draft | 56 | 435.5 | 131 | 918.5 |
| Deferred | 35 | 5658 | 3886 | 8646 |
<!-- /table -->

The median open Draft is 435.5<!-- n:open.age_days.Draft.median --> days old
(1.2<!-- n:open.age_days.Draft.median_years --> years); the median Deferred PEP is
5658<!-- n:open.age_days.Deferred.median --> days old
(15.5<!-- n:open.age_days.Deferred.median_years --> years). Deferred is in practice a final state.

<!-- table:no_rate -->
| Population | Decided | Yes | Rejected | Withdrawn | Yes % | Rejected % | Withdrawn % | No % (Rejected+Withdrawn) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| All types | 593 | 388 | 131 | 74 | 65.4 | 22.1 | 12.5 | 34.6 |
| Standards Track | 489 | 319 | 116 | 54 | 65.2 | 23.7 | 11 | 34.8 |
| All types, excl. governance vote | 586 | 387 | 125 | 74 | 66 | 21.3 | 12.6 | 34 |
| All types, excl. joke PEPs | 591 | 388 | 129 | 74 | 65.7 | 21.8 | 12.5 | 34.3 |
<!-- /table -->

The rate is stable across sensible variants: Standards Track only
(34.8%<!-- n:outcomes.standards_track.no_pct -->), without the
7<!-- n:cleaning.analysis_governance_vote_peps --> governance-model PEPs decided by one vote in
December 2018 (34%<!-- n:outcomes.excl_governance.no_pct -->), and without the
2<!-- n:cleaning.analysis_likely_joke_peps --> April Fools' PEPs that carry an official Rejected
status (34.3%<!-- n:outcomes.excl_jokes.no_pct -->).

### 2.2 Time to a decision

<!-- table:time_to_decision -->
| Measure | Outcome | n | Median days | Q1 | Q3 | IQR | Max |
|---|---|---:|---:|---:|---:|---:|---:|
| created_to_decision | Accepted/Final | 349 | 147 | 47 | 409 | 362 | 3819 |
| created_to_decision | Rejected | 127 | 334 | 57.5 | 1314.5 | 1257 | 7761 |
| created_to_decision | Withdrawn | 72 | 832 | 188.5 | 1879.5 | 1691 | 8658 |
| created_to_decision | Deferred | 33 | 1034 | 378 | 1923 | 1545 | 4094 |
| created_to_decision | Superseded | 25 | 2571 | 789 | 3878 | 3089 | 8433 |
| created_to_decision | Active | 22 | 269.5 | 119.2 | 1210.5 | 1091.2 | 7748 |
| created_to_decision | All decided | 548 | 208.5 | 52.8 | 663.8 | 611 | 8658 |
| created_to_decision_no_batch | Accepted/Final | 339 | 143 | 47 | 401.5 | 354.5 | 3819 |
| created_to_decision_no_batch | Rejected | 114 | 330.5 | 50.2 | 1221.8 | 1171.5 | 7761 |
| created_to_decision_no_batch | Withdrawn | 70 | 735 | 175.5 | 1861.8 | 1686.2 | 8658 |
| created_to_decision_no_batch | Deferred | 21 | 560 | 282 | 1166 | 884 | 2113 |
| created_to_decision_no_batch | Superseded | 25 | 2571 | 789 | 3878 | 3089 | 8433 |
| created_to_decision_no_batch | Active | 21 | 258 | 116 | 429 | 313 | 7748 |
| created_to_decision_no_batch | All decided | 523 | 195 | 50 | 648 | 598 | 8658 |
| created_to_decision_standards_track | Accepted/Final | 312 | 120 | 46.8 | 364 | 317.2 | 3819 |
| created_to_decision_standards_track | Rejected | 112 | 373.5 | 50.8 | 1318.2 | 1267.5 | 7761 |
| created_to_decision_standards_track | Withdrawn | 53 | 645 | 85 | 1697 | 1612 | 8429 |
| created_to_decision_standards_track | Deferred | 30 | 1105 | 385.2 | 2045.2 | 1660 | 4094 |
| created_to_decision_standards_track | Superseded | 16 | 2422.5 | 595.2 | 3066.5 | 2471.2 | 7879 |
| created_to_decision_standards_track | Active | 0 |  |  |  |  |  |
| created_to_decision_standards_track | All decided | 477 | 178 | 49 | 612 | 563 | 8429 |
| first_commit_to_decision | Accepted/Final | 349 | 122 | 41 | 366 | 325 | 3819 |
| first_commit_to_decision | Rejected | 127 | 322 | 52 | 1307 | 1255 | 7760 |
| first_commit_to_decision | Withdrawn | 72 | 713.5 | 162.5 | 1878 | 1715.5 | 8658 |
| first_commit_to_decision | Deferred | 33 | 976 | 356 | 1922 | 1566 | 4086 |
| first_commit_to_decision | Superseded | 25 | 2566 | 753 | 3878 | 3125 | 8433 |
| first_commit_to_decision | Active | 22 | 268.5 | 86.8 | 1208.5 | 1121.8 | 8081 |
| first_commit_to_decision | All decided | 548 | 174 | 48.8 | 611.8 | 563 | 8658 |
| created_to_resolution | Accepted/Final | 52 | 155 | 58.2 | 319.8 | 261.5 | 1782 |
| created_to_resolution | Rejected | 7 | 334 | 162 | 591 | 429 | 1386 |
| created_to_resolution | Withdrawn | 6 | 227 | 112.2 | 556.2 | 444 | 757 |
| created_to_resolution | Deferred | 0 |  |  |  |  |  |
| created_to_resolution | Superseded | 0 |  |  |  |  |  |
| created_to_resolution | Active | 4 | 52.5 | 39.5 | 142 | 102.5 | 382 |
| created_to_resolution | All decided | 65 | 164 | 86 | 342 | 256 | 1782 |
<!-- /table -->

Chart: `output/charts/time_to_decision.png` (distribution of days from `Created` to the decision
commit, per outcome; generated by the run).

The order is the same in every variant: **yes is fastest, rejection is slower, withdrawal is
slowest.** From `Created`, the median accepted PEP is decided after
147<!-- n:time.created_to_decision.Accepted_Final.median --> days
(n = 349<!-- n:time.created_to_decision.Accepted_Final.n -->, interquartile range
47<!-- n:time.created_to_decision.Accepted_Final.q1 --> to 409<!-- n:time.created_to_decision.Accepted_Final.q3 -->),
the median rejected PEP after 334<!-- n:time.created_to_decision.Rejected.median --> days
(n = 127<!-- n:time.created_to_decision.Rejected.n -->) and the median withdrawn PEP after
832<!-- n:time.created_to_decision.Withdrawn.median --> days
(n = 72<!-- n:time.created_to_decision.Withdrawn.n -->). Deferral comes after a median of
1034<!-- n:time.created_to_decision.Deferred.median --> days.

- *Standards Track only:* 120<!-- n:time.created_to_decision_standards_track.Accepted_Final.median -->
  / 373.5<!-- n:time.created_to_decision_standards_track.Rejected.median -->
  / 645<!-- n:time.created_to_decision_standards_track.Withdrawn.median --> days
  (accepted / rejected / withdrawn). Informational and Process PEPs make the accepted median
  longer, not shorter.
- *Without batch commits:* 6<!-- n:cleaning.time_batch_status_commits --> commits set the final
  status of five or more PEPs at once (housekeeping sweeps, joint votes). Dropping their
  51<!-- n:time.batch_commits.peps --> PEPs gives
  143<!-- n:time.created_to_decision_no_batch.Accepted_Final.median --> /
  330.5<!-- n:time.created_to_decision_no_batch.Rejected.median --> /
  735<!-- n:time.created_to_decision_no_batch.Withdrawn.median --> days.
- *From the first commit instead of `Created`:*
  122<!-- n:time.first_commit_to_decision.Accepted_Final.median --> /
  322<!-- n:time.first_commit_to_decision.Rejected.median --> /
  713.5<!-- n:time.first_commit_to_decision.Withdrawn.median --> days.
- *From acceptance to Final:* median 60<!-- n:time.accepted_to_final.median --> days
  (n = 336<!-- n:time.accepted_to_final.n -->); in 92<!-- n:time.accepted_to_final.same_commit -->
  cases the PEP went straight to Final in the decision commit.

The time measures leave out PEPs whose history cannot date a decision: 56<!-- n:cleaning.time_open_excluded -->
open Drafts, 28<!-- n:cleaning.time_decision_at_first_commit_excluded --> PEPs whose current status
was already set in their first commit, and 35<!-- n:cleaning.time_active_to_final_relabel_excluded -->
living documents (release schedules, election PEPs) relabelled from Active to Final in housekeeping
commits. They stay in the outcome counts.

### 2.3 Participation

<!-- table:concentration -->
| Population | People | PEPs | Author credits | Top-1 credit % | PEPs with a top-1 author % | Top-5 credit % | PEPs with a top-5 author % | Top-10 credit % | PEPs with a top-10 author % | Top-20 credit % | PEPs with a top-20 author % | Gini | People with 1 PEP % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Authors, all PEPs | 370 | 746 | 1166 | 4.5 | 7.1 | 18.6 | 26.7 | 26.5 | 35.1 | 37.3 | 48.5 | 0.555 | 54.3 |
| Sponsors (PEPs naming one) | 36 | 110 | 110 | 14.5 | 14.5 | 52.7 | 52.7 | 70 | 70 | 85.5 | 85.5 | 0.519 | 52.8 |
| Delegates (PEPs naming one) | 31 | 121 | 122 | 18 | 18.2 | 60.7 | 60.3 | 77.9 | 77.7 | 91 | 90.9 | 0.575 | 48.4 |
<!-- /table -->

<!-- table:peps_per_author -->
| PEPs authored | People | % of people |
|---|---:|---:|
| 1 | 201 | 54.3 |
| 2 | 68 | 18.4 |
| 3-5 | 55 | 14.9 |
| 6-10 | 27 | 7.3 |
| 11+ | 19 | 5.1 |
<!-- /table -->

Charts: `output/charts/lorenz_authors.png` (Lorenz curve of author credits) and
`output/charts/authors_per_year.png` (active and new authors per `Created` year); both generated
by the run.

**Distinct authors.** 370<!-- n:participation.authors.people --> people wrote the
746<!-- n:participation.authors.peps --> PEPs that name at least one person, with
1166<!-- n:participation.authors.credits --> author credits in total.
232<!-- n:participation.authors.multi_author_peps --> PEPs
(31.1%<!-- n:participation.authors.multi_author_pct -->) have more than one author.

**Concentration.** Most authors write one PEP (54.3%<!-- n:participation.authors.single_pep_people_pct -->
of people), while a small core writes many: the 20 most active authors hold
37.3%<!-- n:participation.authors.top20_credit_share_pct --> of all author credits and appear on
48.5%<!-- n:participation.authors.top20_pep_coverage_pct --> of all PEPs; the top 5 appear on
26.7%<!-- n:participation.authors.top5_pep_coverage_pct -->. The Gini coefficient of credits per
author is 0.555<!-- n:participation.authors.gini -->. The decision-side roles are far more
concentrated than authorship: 31<!-- n:participation.delegates.people --> people are named as
delegate on 121<!-- n:participation.delegates.peps --> PEPs, and the five most frequent delegates
cover 60.3%<!-- n:participation.delegates.top5_pep_coverage_pct --> of them; for sponsors the top
five cover 52.7%<!-- n:participation.sponsors.top5_pep_coverage_pct --> of the
110<!-- n:participation.sponsors.peps --> PEPs that name a sponsor. These are aggregate patterns;
the report does not rank individuals.

**New authors over time.** The table below counts, per `Created` year, the PEPs created, how
they ended, the active and new authors, and the debut PEPs (PEPs with at least one first-time
author). New authors keep arriving in every period: for example
23<!-- n:by_year.2000.new_authors --> in 2000, 7<!-- n:by_year.2017.new_authors --> in 2017,
27<!-- n:by_year.2023.new_authors --> in 2023 and 25<!-- n:by_year.2025.new_authors --> in 2025.
PEP creation peaked in 2001<!-- n:by_year.peak_created_year --> with 50<!-- n:by_year.peak_created_count --> new PEPs and reached
45<!-- n:by_year.2025.created --> again in 2025. The "cohort" columns for the latest years are
mostly Draft, because those PEPs have not been decided yet (see §2.7).

<!-- table:by_year -->
| Year | PEPs created | cohort Accepted/Final | cohort Rejected | cohort Withdrawn | cohort Deferred | cohort Superseded | cohort Active | cohort Draft | cohort no % | Active authors | New authors | Debut PEPs | Debut PEPs % | Decisions (commit year) | Accepted/Final decided | Rejected decided | Withdrawn decided |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1996 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 1 | 100 | 0 | 0 | 0 | 0 |
| 1997 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 |
| 1998 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 |
| 1999 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2000 | 40 | 19 | 8 | 5 | 4 | 2 | 2 | 0 | 40.6 | 24 | 23 | 17 | 42.5 | 8 | 7 | 1 | 0 |
| 2001 | 50 | 18 | 18 | 5 | 2 | 2 | 5 | 0 | 56.1 | 37 | 22 | 19 | 38 | 22 | 17 | 5 | 0 |
| 2002 | 30 | 11 | 7 | 3 | 2 | 2 | 5 | 0 | 47.6 | 26 | 16 | 14 | 46.7 | 10 | 8 | 2 | 0 |
| 2003 | 27 | 13 | 7 | 3 | 3 | 1 | 0 | 0 | 43.5 | 36 | 23 | 17 | 63 | 6 | 5 | 1 | 0 |
| 2004 | 11 | 3 | 5 | 1 | 1 | 0 | 1 | 0 | 66.7 | 11 | 2 | 2 | 18.2 | 11 | 9 | 2 | 0 |
| 2005 | 16 | 6 | 5 | 2 | 0 | 3 | 0 | 0 | 53.8 | 12 | 3 | 3 | 18.8 | 31 | 11 | 17 | 3 |
| 2006 | 23 | 19 | 2 | 2 | 0 | 0 | 0 | 0 | 17.4 | 19 | 10 | 8 | 34.8 | 21 | 7 | 6 | 8 |
| 2007 | 32 | 18 | 10 | 1 | 2 | 1 | 0 | 0 | 37.9 | 23 | 11 | 9 | 28.1 | 54 | 32 | 20 | 2 |
| 2008 | 10 | 6 | 2 | 2 | 0 | 0 | 0 | 0 | 40 | 15 | 9 | 6 | 60 | 9 | 5 | 3 | 1 |
| 2009 | 24 | 13 | 5 | 3 | 1 | 1 | 1 | 0 | 38.1 | 22 | 7 | 6 | 25 | 7 | 5 | 1 | 1 |
| 2010 | 7 | 4 | 0 | 1 | 2 | 0 | 0 | 0 | 20 | 10 | 2 | 2 | 28.6 | 9 | 8 | 0 | 1 |
| 2011 | 16 | 8 | 1 | 3 | 2 | 1 | 1 | 0 | 33.3 | 16 | 8 | 5 | 31.2 | 12 | 8 | 0 | 4 |
| 2012 | 28 | 16 | 3 | 4 | 3 | 2 | 0 | 0 | 30.4 | 26 | 15 | 15 | 53.6 | 30 | 24 | 6 | 0 |
| 2013 | 27 | 19 | 3 | 1 | 1 | 2 | 1 | 0 | 17.4 | 32 | 15 | 9 | 33.3 | 25 | 16 | 5 | 4 |
| 2014 | 24 | 14 | 3 | 5 | 0 | 0 | 0 | 2 | 36.4 | 23 | 9 | 8 | 33.3 | 11 | 8 | 0 | 3 |
| 2015 | 29 | 15 | 7 | 4 | 3 | 0 | 0 | 0 | 42.3 | 31 | 14 | 13 | 44.8 | 20 | 13 | 3 | 4 |
| 2016 | 30 | 17 | 3 | 4 | 3 | 2 | 1 | 0 | 29.2 | 28 | 13 | 10 | 33.3 | 22 | 17 | 2 | 3 |
| 2017 | 26 | 12 | 5 | 4 | 2 | 2 | 1 | 0 | 42.9 | 24 | 7 | 6 | 23.1 | 26 | 12 | 12 | 2 |
| 2018 | 26 | 11 | 8 | 3 | 1 | 1 | 2 | 0 | 50 | 32 | 12 | 7 | 26.9 | 23 | 9 | 7 | 7 |
| 2019 | 32 | 21 | 4 | 3 | 0 | 1 | 2 | 1 | 25 | 40 | 21 | 13 | 40.6 | 33 | 20 | 10 | 3 |
| 2020 | 36 | 24 | 6 | 3 | 0 | 2 | 0 | 1 | 27.3 | 43 | 17 | 12 | 33.3 | 27 | 20 | 3 | 4 |
| 2021 | 30 | 19 | 5 | 0 | 1 | 0 | 3 | 2 | 20.8 | 40 | 17 | 14 | 46.7 | 22 | 16 | 5 | 1 |
| 2022 | 25 | 21 | 2 | 0 | 0 | 0 | 1 | 1 | 8.7 | 33 | 12 | 11 | 44 | 32 | 22 | 6 | 4 |
| 2023 | 35 | 16 | 7 | 3 | 0 | 0 | 4 | 5 | 38.5 | 57 | 27 | 17 | 48.6 | 32 | 26 | 4 | 2 |
| 2024 | 34 | 15 | 3 | 5 | 1 | 0 | 2 | 8 | 34.8 | 41 | 18 | 14 | 41.2 | 31 | 21 | 2 | 8 |
| 2025 | 45 | 22 | 2 | 2 | 1 | 0 | 4 | 14 | 15.4 | 61 | 25 | 17 | 37.8 | 31 | 23 | 4 | 4 |
| 2026 | 32 | 6 | 0 | 2 | 0 | 0 | 2 | 22 | 25 | 41 | 10 | 8 | 25 | 28 | 19 | 4 | 5 |
<!-- /table -->

Charts: `output/charts/created_per_year.png` and `output/charts/decisions_per_year.png`
(generated by the run).

### 2.4 Change over time at the process-change points

**(a) Who decides: eras by decision date.**

<!-- table:eras_by_decision -->
| Era (by decision commit) | decisions | accepted_final | rejected | withdrawn | governance_vote | active_relabels | no_pct | rejected_pct | withdrawn_pct | no_pct_excl_governance_vote | with_delegate_pct | no_delegate_pct | time_Accepted_Final_n | time_Accepted_Final_median_days | time_Accepted_Final_q1 | time_Accepted_Final_q3 | time_Rejected_n | time_Rejected_median_days | time_Rejected_q1 | time_Rejected_q3 | time_Withdrawn_n | time_Withdrawn_median_days | time_Withdrawn_q1 | time_Withdrawn_q3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bdfl | 348 | 219 | 87 | 42 | 0 | 14 | 37.1 | 25 | 12.1 | 37.1 | 11.8 | 88.2 | 202 | 116 | 30.2 | 446 | 83 | 581 | 43 | 1440 | 41 | 1000 | 448 | 1771 |
| interregnum | 9 | 2 | 6 | 1 | 7 | 0 |  |  |  |  |  |  | 2 |  |  |  | 6 |  |  |  | 0 |  |  |  |
| steering_council | 236 | 167 | 38 | 31 | 0 | 21 | 29.2 | 16.1 | 13.1 | 29.2 | 28.4 | 71.6 | 145 | 170 | 73 | 370 | 38 | 237.5 | 69.2 | 750 | 31 | 631 | 158.5 | 2649 |
<!-- /table -->

The interregnum has only 9<!-- n:era_decisions.interregnum.decisions --> decisions, and
7<!-- n:era_decisions.interregnum.governance_vote --> of them are the governance vote, so it is
reported as counts only. Comparing the BDFL era with the SC era:

- The "no" share fell from 37.1%<!-- n:era_decisions.bdfl.no_pct --> to
  29.2%<!-- n:era_decisions.steering_council.no_pct -->. The whole fall is in rejections
  (25%<!-- n:era_decisions.bdfl.rejected_pct --> → 16.1%<!-- n:era_decisions.steering_council.rejected_pct -->);
  withdrawals stayed level (12.1%<!-- n:era_decisions.bdfl.withdrawn_pct --> →
  13.1%<!-- n:era_decisions.steering_council.withdrawn_pct -->).
- Delegation did **not** rise with the council. The era table shows
  11.8%<!-- n:era_decisions.bdfl.with_delegate_pct --> of BDFL-era decisions naming a delegate
  against 28.4%<!-- n:era_decisions.steering_council.with_delegate_pct --> in the SC era, but the
  `BDFL-Delegate` header only exists since PEP 1 formalised the "PEP czar" on 2012-05-05/06
  ([commit fcbc01ee](https://github.com/python/peps/commit/fcbc01ee4544d614ffa4f9ab80b54a7e169ca842);
  process-change row 8). Splitting the BDFL era at that date:

<!-- table:delegate_by_period -->
| Period (by decision commit) | From | To (exclusive) | Decisions | With delegate | With delegate % | No delegate % |
|---|---|---|---:|---:|---:|---:|
| bdfl_before_delegate_header |  | 2012-05-06 | 221 | 1 | 0.5 | 99.5 |
| bdfl_after_delegate_header | 2012-05-06 | 2018-07-12 | 127 | 40 | 31.5 | 68.5 |
| interregnum | 2018-07-12 | 2019-02-04 | 9 | 0 |  |  |
| steering_council | 2019-02-04 |  | 236 | 67 | 28.4 | 71.6 |
<!-- /table -->

  Before the header, 1<!-- n:delegate_by_period.bdfl_before_delegate_header.with_delegate --> of
  221<!-- n:delegate_by_period.bdfl_before_delegate_header.decisions --> decisions names a delegate
  (0.5%<!-- n:delegate_by_period.bdfl_before_delegate_header.with_delegate_pct -->); in the late BDFL years
  40<!-- n:delegate_by_period.bdfl_after_delegate_header.with_delegate --> of
  127<!-- n:delegate_by_period.bdfl_after_delegate_header.decisions -->
  (31.5%<!-- n:delegate_by_period.bdfl_after_delegate_header.with_delegate_pct -->); under the council
  67<!-- n:delegate_by_period.steering_council.with_delegate --> of
  236<!-- n:delegate_by_period.steering_council.decisions -->
  (28.4%<!-- n:delegate_by_period.steering_council.with_delegate_pct -->). Delegation was introduced under the
  BDFL in 2012, and the council kept roughly the late-BDFL rate.
- 43<!-- n:era_decisions.steering_council.created_in_bdfl_era.decisions --> of the SC-era
  decisions (18.2%<!-- n:era_decisions.steering_council.created_in_bdfl_era.pct -->) concern PEPs
  created before 2018-07-12: 13<!-- n:era_decisions.steering_council.created_in_bdfl_era.Withdrawn -->
  of the 31<!-- n:era_decisions.steering_council.withdrawn --> withdrawals
  (41.9%<!-- n:era_decisions.steering_council.created_in_bdfl_era.Withdrawn_pct -->),
  9<!-- n:era_decisions.steering_council.created_in_bdfl_era.Rejected --> of the
  38<!-- n:era_decisions.steering_council.rejected --> rejections and
  21<!-- n:era_decisions.steering_council.created_in_bdfl_era.Accepted_Final --> of the
  167<!-- n:era_decisions.steering_council.accepted_final --> acceptances. Part of the council's
  work is clearing an inherited backlog.
- Accepted PEPs took longer from `Created` to the acceptance commit
  (median 116<!-- n:era_decisions.bdfl.time_Accepted_Final_median_days --> →
  170<!-- n:era_decisions.steering_council.time_Accepted_Final_median_days --> days), while
  rejections came faster (581<!-- n:era_decisions.bdfl.time_Rejected_median_days --> →
  237.5<!-- n:era_decisions.steering_council.time_Rejected_median_days --> days) and so did
  withdrawals (1000<!-- n:era_decisions.bdfl.time_Withdrawn_median_days --> →
  631<!-- n:era_decisions.steering_council.time_Withdrawn_median_days --> days). §2.7 explains why
  the withdrawal and acceptance medians are weak evidence.

**(b) Who can propose: the sponsor rule, split by `Created`.**

<!-- table:sponsor_rule_split -->
| Group (by Created) | From | peps | decided | yes | rejected | withdrawn | open | open_pct | no_pct | no_pct_if_open_all_yes | no_pct_if_open_all_no | authors | new_authors | debut_peps | debut_peps_pct | debut_sponsor_pct | mean_authors_per_pep | top5_credit_share_pct | gini | sponsor_pct | delegate_pct | discussions_to_pct | discourse_pct | mailing_list_pct |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| before_sponsor_rule |  | 481 | 405 | 247 | 102 | 56 | 34 | 7.1 | 39 | 36 | 43.7 | 225 | 225 | 179 | 37.2 | 0.6 | 1.4 | 24.1 | 0.553 | 0.2 | 13.5 | 15.8 | 2.5 | 31.6 |
| after_sponsor_rule | 2019-03-04 | 266 | 188 | 141 | 29 | 18 | 57 | 21.4 | 25 | 19.2 | 42.4 | 197 | 145 | 104 | 39.1 | 63.5 | 1.8 | 14.2 | 0.452 | 41 | 21.1 | 83.5 | 75.6 | 21.4 |
<!-- /table -->

Before 2019-03-04, 0.2%<!-- n:sponsor_rule_split.before_sponsor_rule.sponsor_pct --> of PEPs name a
sponsor; after it, 41%<!-- n:sponsor_rule_split.after_sponsor_rule.sponsor_pct -->. The "before"
value is near zero by construction: the `Sponsor` header was created by the same 2019 change to
PEP 1, so a PEP could not name a sponsor earlier. Because PEP 1
says the `Sponsor` header is left out when a core developer is an author
([§1.2](#12-who-may-propose-a-change)), this share is roughly the share of new PEPs whose authors
needed someone else to vouch for them. Among debut PEPs alone (at least one first-time author)
the share naming a sponsor went from 0.6%<!-- n:sponsor_rule_split.before_sponsor_rule.debut_sponsor_pct -->
to 63.5%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_sponsor_pct -->: most newcomers now
enter through a sponsor. The rule did not reduce the inflow of first-time authors:
debut PEPs are 37.2%<!-- n:sponsor_rule_split.before_sponsor_rule.debut_peps_pct --> of PEPs before
and 39.1%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_peps_pct --> after. PEPs have more
authors on average (1.4<!-- n:sponsor_rule_split.before_sponsor_rule.mean_authors_per_pep --> →
1.8<!-- n:sponsor_rule_split.after_sponsor_rule.mean_authors_per_pep -->), and authorship is
less concentrated: the top 5 authors of each period hold
24.1%<!-- n:sponsor_rule_split.before_sponsor_rule.top5_credit_share_pct --> of credits before
and 14.2%<!-- n:sponsor_rule_split.after_sponsor_rule.top5_credit_share_pct --> after (Gini
0.553<!-- n:sponsor_rule_split.before_sponsor_rule.gini --> →
0.452<!-- n:sponsor_rule_split.after_sponsor_rule.gini -->). The "no" rate of the post-rule cohort
is lower (39%<!-- n:sponsor_rule_split.before_sponsor_rule.no_pct --> →
25%<!-- n:sponsor_rule_split.after_sponsor_rule.no_pct -->), but
21.4%<!-- n:sponsor_rule_split.after_sponsor_rule.open_pct --> of that cohort is still open; if
every open PEP ended as "no", the rate would be
42.4%<!-- n:sponsor_rule_split.after_sponsor_rule.no_pct_if_open_all_no -->.

The same comparison with three eras by `Created` gives the same picture:

<!-- table:eras_by_created -->
| Group (by Created) | From | peps | decided | yes | rejected | withdrawn | open | open_pct | no_pct | no_pct_if_open_all_yes | no_pct_if_open_all_no | authors | new_authors | debut_peps | debut_peps_pct | debut_sponsor_pct | mean_authors_per_pep | top5_credit_share_pct | gini | sponsor_pct | delegate_pct | discussions_to_pct | discourse_pct | mailing_list_pct |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bdfl |  | 467 | 392 | 240 | 96 | 56 | 34 | 7.3 | 38.8 | 35.7 | 43.7 | 219 | 219 | 175 | 37.5 | 0.6 | 1.4 | 24.3 | 0.546 | 0.2 | 13.7 | 16.1 | 2.6 | 32.1 |
| interregnum | 2018-07-12 | 12 | 11 | 5 | 6 | 0 | 0 | 0 | 54.5 | 54.5 | 54.5 | 21 | 5 | 3 | 25 | 0 | 2.7 | 46.7 | 0.244 | 0 | 0 | 0 | 0 | 0 |
| steering_council | 2019-02-04 | 268 | 190 | 143 | 29 | 18 | 57 | 21.3 | 24.7 | 19 | 42.1 | 198 | 146 | 105 | 39.2 | 62.9 | 1.8 | 14.1 | 0.454 | 40.7 | 21.3 | 83.2 | 75 | 22 |
<!-- /table -->

**(c) Where discussion happens: venue, split by `Created`.**

<!-- table:venue_split -->
| Group (by Created) | From | peps | decided | yes | rejected | withdrawn | open | open_pct | no_pct | no_pct_if_open_all_yes | no_pct_if_open_all_no | authors | new_authors | debut_peps | debut_peps_pct | debut_sponsor_pct | mean_authors_per_pep | top5_credit_share_pct | gini | sponsor_pct | delegate_pct | discussions_to_pct | discourse_pct | mailing_list_pct |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| before_discussions_to_required |  | 580 | 491 | 311 | 118 | 62 | 39 | 6.7 | 36.7 | 34 | 41.3 | 283 | 283 | 220 | 37.9 | 11.4 | 1.5 | 21.8 | 0.554 | 6.6 | 16.2 | 25.7 | 10.2 | 33.3 |
| discussions_to_required | 2022-02-22 | 15 | 13 | 12 | 1 | 0 | 1 | 6.7 | 7.7 | 7.1 | 14.3 | 21 | 4 | 4 | 26.7 | 75 | 1.6 | 33.3 | 0.115 | 33.3 | 13.3 | 93.3 | 93.3 | 66.7 |
| discourse_official | 2022-09-20 | 152 | 89 | 65 | 12 | 12 | 51 | 33.6 | 27 | 17.1 | 53.6 | 139 | 83 | 59 | 38.8 | 66.1 | 1.9 | 15.5 | 0.388 | 44.1 | 16.4 | 88.8 | 92.1 | 3.9 |
<!-- /table -->

<!-- table:venue_by_year -->
| Year (Created) | PEPs | Discourse | Mailing list | Both | Neither | Discourse % | Mailing list % |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1996 | 1 | 0 | 1 | 0 | 0 | 0 | 100 |
| 1997 | 0 | 0 | 0 | 0 | 0 |  |  |
| 1998 | 0 | 0 | 0 | 0 | 0 |  |  |
| 1999 | 1 | 0 | 1 | 0 | 0 | 0 | 100 |
| 2000 | 40 | 0 | 0 | 0 | 40 | 0 | 0 |
| 2001 | 50 | 0 | 6 | 0 | 44 | 0 | 12 |
| 2002 | 30 | 2 | 3 | 2 | 27 | 6.7 | 10 |
| 2003 | 27 | 0 | 3 | 0 | 24 | 0 | 11.1 |
| 2004 | 11 | 0 | 1 | 0 | 10 | 0 | 9.1 |
| 2005 | 16 | 0 | 2 | 0 | 14 | 0 | 12.5 |
| 2006 | 23 | 0 | 2 | 0 | 21 | 0 | 8.7 |
| 2007 | 32 | 0 | 5 | 0 | 27 | 0 | 15.6 |
| 2008 | 10 | 0 | 2 | 0 | 8 | 0 | 20 |
| 2009 | 24 | 1 | 6 | 1 | 18 | 4.2 | 25 |
| 2010 | 7 | 0 | 4 | 0 | 3 | 0 | 57.1 |
| 2011 | 16 | 0 | 5 | 0 | 11 | 0 | 31.2 |
| 2012 | 28 | 0 | 17 | 0 | 11 | 0 | 60.7 |
| 2013 | 27 | 1 | 20 | 0 | 6 | 3.7 | 74.1 |
| 2014 | 24 | 2 | 14 | 0 | 8 | 8.3 | 58.3 |
| 2015 | 29 | 1 | 17 | 1 | 12 | 3.4 | 58.6 |
| 2016 | 30 | 1 | 19 | 1 | 11 | 3.3 | 63.3 |
| 2017 | 26 | 1 | 18 | 1 | 8 | 3.8 | 69.2 |
| 2018 | 26 | 3 | 4 | 1 | 20 | 11.5 | 15.4 |
| 2019 | 32 | 15 | 10 | 1 | 8 | 46.9 | 31.2 |
| 2020 | 36 | 13 | 19 | 2 | 6 | 36.1 | 52.8 |
| 2021 | 30 | 15 | 12 | 4 | 7 | 50 | 40 |
| 2022 | 25 | 23 | 14 | 14 | 2 | 92 | 56 |
| 2023 | 35 | 32 | 2 | 2 | 3 | 91.4 | 5.7 |
| 2024 | 34 | 31 | 0 | 0 | 3 | 91.2 | 0 |
| 2025 | 45 | 43 | 2 | 2 | 2 | 95.6 | 4.4 |
| 2026 | 32 | 29 | 0 | 0 | 3 | 90.6 | 0 |
<!-- /table -->

The venue is classified from the hosts of the URLs in `Discussions-To`, `Post-History` and
`Resolution` at the pinned commit (discuss.python.org vs mail.python.org). After the 2022-09-20
switch, 92.1%<!-- n:venue_split.discourse_official.discourse_pct --> of new PEPs link a Discourse
thread and 3.9%<!-- n:venue_split.discourse_official.mailing_list_pct --> a mailing list.
The move started well before the rule: in 2019 already
46.9%<!-- n:venue_by_year.2019.discourse_pct --> of new PEPs linked Discourse, and 2022 is the
crossover year, with 92%<!-- n:venue_by_year.2022.discourse_pct --> linking Discourse and
56%<!-- n:venue_by_year.2022.mailing_list_pct --> still linking a list. `Discussions-To` is now
required, yet only 88.8%<!-- n:venue_split.discourse_official.discussions_to_pct --> of PEPs created
after the switch carry it (25.7%<!-- n:venue_split.before_discussions_to_required.discussions_to_pct -->
before the requirement).

### 2.5 Data cleaning

The full rule list, with the affected count and a description for each rule, is generated as
`output/cleaning_log.md` (and `output/cleaning_log.csv`); every record a rule touches is listed
there. Every record removed from any part of the analysis is in `output/excluded_records.csv`
(rule, record, reason). Both are produced by `uv run pep-analysis all`. The rules, grouped by
stage:

| Stage | Rule (log id) | Action | Records |
|---|---|---|---:|
| Files | Non-PEP files in the tree (images, scripts, build files, template) (`files_non_pep`) | excluded | 165<!-- n:cleaning.files_non_pep --> files |
| Files | PEP-named test fixtures outside `peps/` (`files_test_fixture_peps`) | excluded | 4<!-- n:cleaning.files_test_fixture_peps --> files |
| Files | PEP 0 index file (generated at build time) (`files_pep0_index`) | excluded | 0<!-- n:cleaning.files_pep0_index --> |
| Headers | Historic file versions that are not UTF-8, decoded as Latin-1 (`headers_latin1_fallback`) | normalised | 134<!-- n:cleaning.headers_latin1_fallback --> versions |
| Headers | Non-header lines inside old preambles (e.g. `Version $Revision$`) skipped (`headers_non_header_lines_skipped`) | normalised | 6<!-- n:cleaning.headers_non_header_lines_skipped --> lines |
| Headers | Values padded for column alignment (`headers_alignment_whitespace`) | normalised | 6<!-- n:cleaning.headers_alignment_whitespace --> PEPs |
| Headers | Missing preamble / missing required header / number mismatch (`headers_missing_preamble`, `headers_missing_required`, `headers_number_mismatch`) | checked | 0<!-- n:cleaning.headers_missing_preamble --> / 0<!-- n:cleaning.headers_missing_required --> / 0<!-- n:cleaning.headers_number_mismatch --> |
| Statuses | Current status needing normalisation or unknown (`status_current_normalised`, `status_current_unknown`) | checked | 0<!-- n:cleaning.status_current_normalised --> / 0<!-- n:cleaning.status_current_unknown --> |
| Statuses | Historic status values normalised (case, `Incomplete`→Draft, `Replaced`→Superseded, typos) (`status_history_normalised`) | normalised | 199<!-- n:cleaning.status_history_normalised --> versions |
| Statuses | Historic versions without a usable status; previous status carried forward (`status_history_unusable`) | fallback | 7<!-- n:cleaning.status_history_unusable --> versions |
| Statuses | Joke PEP with status `April Fool!` (`analysis_april_fool`) | excluded | 1<!-- n:cleaning.analysis_april_fool --> PEP |
| Dates | `Created` formats; unparseable dates (`created_format`, `created_unparseable`) | info / excluded | 748<!-- n:cleaning.created_format --> parsed / 0<!-- n:cleaning.created_unparseable --> |
| Dates | `Resolution` carrying a parseable date (`resolution_has_date`) | info | 70<!-- n:cleaning.resolution_has_date --> PEPs |
| Dates | `Resolution` date before `Created` (source typo) (`dates_resolution_before_created`) | excluded from resolution measures | 1<!-- n:cleaning.dates_resolution_before_created --> PEP |
| Dates | `Created` later than the first commit (`dates_created_after_first_commit`) | flagged | 16<!-- n:cleaning.dates_created_after_first_commit --> PEPs |
| Dates | First commit more than 30 days after `Created` (`dates_first_commit_over_30d_after_created`) | flagged | 106<!-- n:cleaning.dates_first_commit_over_30d_after_created --> PEPs |
| Dates | `Created` before the repository existed (`dates_created_before_pep_process`) | flagged | 5<!-- n:cleaning.dates_created_before_pep_process --> PEPs |
| History | Renames followed / `.txt`→`.rst` / moved into `peps/` (`history_renames_followed`, `history_txt_to_rst`, `history_moved_into_peps_dir`) | info | 624<!-- n:cleaning.history_renames_followed --> / 436<!-- n:cleaning.history_txt_to_rst --> / 623<!-- n:cleaning.history_moved_into_peps_dir --> PEPs |
| History | Bulk-rename commits followed as renames (`history_bulk_rename_commits`) | info | 3<!-- n:cleaning.history_bulk_rename_commits --> commits |
| History | Files deleted and re-added, lineage joined by number (`history_readded`) | flagged | 3<!-- n:cleaning.history_readded --> PEPs |
| History | Two files that swapped content in one commit; older history re-attributed (`history_file_swaps`) | normalised | 2<!-- n:cleaning.history_file_swaps --> PEPs |
| History | Versions re-sorted by committer time (parallel Mercurial-era branches) (`history_topo_order_differs_from_dates`) | normalised | 10<!-- n:cleaning.history_topo_order_differs_from_dates --> PEPs |
| History | Bulk-add commits; first-commit date falls back to `Created` (`history_bulk_add_commits`, `history_first_commit_bulk`, `time_first_commit_fallback`) | fallback | 2<!-- n:cleaning.history_bulk_add_commits --> commits, 12<!-- n:cleaning.history_first_commit_bulk --> PEPs, 9<!-- n:cleaning.time_first_commit_fallback --> used |
| History | Repository-conversion commits (`history_conversion_tool_commits`) | info | 4<!-- n:cleaning.history_conversion_tool_commits --> commits |
| History | Non-draft status already set in the first commit (`history_status_at_first_commit`) | excluded from time | 28<!-- n:cleaning.time_decision_at_first_commit_excluded --> PEPs |
| History | Drafts that never changed status (`history_draft_never_changed`) | info | 54<!-- n:cleaning.history_draft_never_changed --> PEPs |
| History | Active→Final housekeeping relabels (`history_active_to_final_relabel`) | excluded from time | 35<!-- n:cleaning.history_active_to_final_relabel --> PEPs |
| History | Commits setting five or more final statuses at once (`time_batch_status_commits`) | sensitivity variant | 6<!-- n:cleaning.time_batch_status_commits --> commits |
| History | Author and committer dates more than a day apart; local dates out of order (`history_author_vs_committer_date`, `history_local_dates_out_of_order`) | info | 1<!-- n:cleaning.history_author_vs_committer_date --> / 1<!-- n:cleaning.history_local_dates_out_of_order --> PEPs |
| Analysis | Open Drafts left out of time to decision (`time_open_excluded`) | excluded from time | 56<!-- n:cleaning.time_open_excluded --> PEPs |
| Analysis | Rejections decided before Withdrawn was first used in any status history (2005-05-28<!-- n:withdrawn.first_use_date -->) (`analysis_rejected_before_first_withdrawn_use`) | flagged | 12<!-- n:cleaning.analysis_rejected_before_first_withdrawn_use --> PEPs |
| Analysis | Governance-model PEPs decided by one vote (`analysis_governance_vote_peps`) | variant | 7<!-- n:cleaning.analysis_governance_vote_peps --> PEPs |
| Analysis | April Fools' PEPs with an official status (`analysis_likely_joke_peps`) | variant | 2<!-- n:cleaning.analysis_likely_joke_peps --> PEPs |
| Analysis | Eras with fewer than 20 decisions shown as counts only (`analysis_small_era_counts_only`) | flagged | 1<!-- n:cleaning.analysis_small_era_counts_only --> era |
| People | E-mail addresses stripped (used only to merge aliases) (`people_email_removed`, `people_obfuscated_email`) | normalised | 1291<!-- n:cleaning.people_email_removed --> / 49<!-- n:cleaning.people_obfuscated_email --> entries |
| People | Multi-author headers split (`people_multiple_authors`) | normalised | 232<!-- n:cleaning.people_multiple_authors --> PEPs |
| People | Spellings merged into one person (accents, case, same address) (`people_spellings_merged`) | normalised | 3<!-- n:cleaning.people_spellings_merged --> spellings |
| People | Group named as author, not a person (`people_group_author_excluded`) | excluded from people counts | 1<!-- n:cleaning.people_group_author_excluded --> entry |

**Excluded records, reconciled.** The tree has 165<!-- n:cleaning.files_non_pep --> non-PEP files
and 4<!-- n:cleaning.files_test_fixture_peps --> fixtures besides the
748<!-- n:corpus.pep_files --> PEP files; one April Fool PEP leaves
747<!-- n:corpus.analysed -->. Nothing else is dropped from the outcome counts. Time to decision
additionally leaves out the open Drafts, the PEPs decided in their first commit and the Active→Final
relabels listed above; people counts leave out the one group author. Every one of these records
is named in `output/excluded_records.csv`.

### 2.6 Hand spot-checks

I checked PEPs chosen for being typical or awkward (old, renamed, renumbered, multi-author,
decided by a delegate, stalled, at an era boundary) against the raw repository with three
commands (`P` = the pinned commit, `NNNN` = the zero-padded number):

- **H**, header at the pinned commit: `git -C data/peps show $P:peps/pep-NNNN.rst | sed '/^$/q'`
- **L**, status history across renames:
  `git -C data/peps log $P --follow --format='C %h %cI %s' -p -- peps/pep-NNNN.rst | grep -E '^C |^[-+]Status:'`
- **C**, one commit: `git -C data/peps show -s --format='%H %cI %s' <hash>`

**Pipeline side.** The values the pipeline produced for the checked PEPs are generated as
`output/tables/spot_checks.md` and copied here, so `verify-report` checks them. Dates are commit
calendar dates in the committer's recorded time zone (§2.0); "Authors" is a count of people, not
names.

<!-- table:spot_checks -->
| PEP | Status | Type | Created | First commit | Decision commit date | Decision commit | Decision era | Final since | Authors | Flags |
|---:|---|---|---|---|---|---|---|---|---:|---|
| 1 | Active | Process | 2000-06-13 | 2000-07-13 | 2001-03-21 | ea8b327a | bdfl |  | 4 | first commit bulk |
| 8 | Active | Process | 2001-07-05 | 2001-07-05 | 2001-07-05 | 80caa682 | bdfl |  | 3 | decided at first commit |
| 13 | Active | Process | 2018-12-16 | 2018-08-25 | 2018-08-25 | 8901a861 | interregnum |  | 0 | first commit bulk; decided at first commit |
| 201 | Final | Standards Track | 2000-07-13 | 2000-07-13 | 2000-08-03 | 8a03f9cf | bdfl | 2000-09-23 | 1 | first commit bulk |
| 204 | Rejected | Standards Track | 2000-07-14 | 2000-07-14 | 2000-11-01 | 2ec18ca9 | bdfl |  | 1 |  |
| 245 | Rejected | Standards Track | 2001-01-11 | 2001-03-21 | 2006-04-06 | 03c79fc1 | bdfl |  | 1 |  |
| 250 | Final | Standards Track | 2001-03-30 | 2001-04-18 | 2001-08-14 | 1a638d1d | bdfl | 2001-08-14 | 1 |  |
| 357 | Final | Standards Track | 2006-02-09 | 2006-02-09 | 2006-03-07 | 9fab3b64 | bdfl | 2006-03-07 | 1 |  |
| 404 | Final | Informational | 2011-11-09 | 2011-10-31 | 2011-11-09 | 0c3b3b07 | bdfl | 2011-11-09 | 1 |  |
| 418 | Final | Standards Track | 2012-03-26 | 2012-03-27 | 2012-04-29 | 5612dc3c | bdfl | 2012-05-01 | 4 |  |
| 458 | Accepted | Standards Track | 2013-09-27 | 2013-11-15 | 2020-02-15 | 4751318c | steering_council |  | 7 |  |
| 484 | Final | Standards Track | 2014-09-29 | 2015-01-08 | 2015-05-22 | 768662f9 | bdfl | 2022-03-04 | 3 |  |
| 501 | Withdrawn | Standards Track | 2015-08-08 | 2015-08-08 | 2024-10-19 | 8ae21fff | steering_council |  | 2 |  |
| 572 | Final | Standards Track | 2018-02-28 | 2018-02-28 | 2018-07-11 | 8846efd6 | bdfl | 2022-11-06 | 3 |  |
| 618 | Final | Standards Track | 2020-05-01 | 2020-05-01 | 2020-06-17 | f95ed1c2 | steering_council | 2020-06-23 | 1 |  |
| 622 | Superseded | Standards Track | 2020-06-23 | 2020-06-23 | 2020-10-01 | 0c87b5a0 | steering_council |  | 6 |  |
| 734 | Final | Standards Track | 2023-11-06 | 2023-11-27 | 2025-06-06 | 80899353 | steering_council | 2025-07-06 | 1 |  |
| 820 | Final | Standards Track | 2025-12-19 | 2026-01-06 | 2026-04-29 | d9c120f6 | steering_council | 2026-07-29 | 1 |  |
| 838 | Draft | Standards Track | 2026-07-15 | 2026-07-16 |  |  |  |  | 1 |  |
| 3120 | Final | Standards Track | 2007-04-15 | 2007-04-27 | 2007-05-10 | c91f1215 | bdfl | 2007-07-29 | 1 |  |
| 3136 | Rejected | Standards Track | 2007-06-30 | 2007-06-30 | 2007-07-18 | 3a1300c5 | bdfl |  | 1 |  |
| 3150 | Deferred | Standards Track | 2010-07-09 | 2010-07-20 | 2012-09-05 | 36006c87 | bdfl |  | 1 |  |
| 8016 | Accepted | Informational | 2018-11-01 | 2018-11-05 | 2018-12-17 | 5bd92c74 | interregnum |  | 2 | governance vote |
| 8100 | Final | Informational | 2019-01-03 | 2019-01-07 | 2023-02-02 | 5bdec964 | steering_council | 2023-02-02 | 2 | Active->Final relabel |
<!-- /table -->

**Raw-repository side.** What the commands above show for the same PEPs, with permalinks.

| PEP | Why chosen | Raw repository (command output) | Cmd | Evidence | Match with the pipeline row |
|---|---|---|---|---|---|
| 1 | early, renamed twice, bulk first commit | `Status: Active`, `Type: Process`, `Created: 13-Jun-2000`; first commit `41021a4b` 2000-07-13 (initial bulk import); `ea8b327a` 2001-03-21 `Draft→Active` | H, L | [pep-0001.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst), [ea8b327a](https://github.com/python/peps/commit/ea8b327a2f824b8769638852d6b3c9016bf02ec4) | yes |
| 8 | Active since its first commit | `80caa682` 2001-07-05 adds the file as `Status: Active` | L | [pep-0008.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0008.rst) | yes |
| 13 | number reused, group author | `Author: The Python core team and community`, `Created: 16-Dec-2018`; today's file added by `8901a861` 2018-08-25 ("Initial crop of governance model PEPs") already `Status: Active`; the older history under this number belongs to another PEP, moved to 103 in 2015 | H, L, C | [pep-0013.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst), [8901a861](https://github.com/python/peps/commit/8901a86138968325aa428ebdb164af2b16e51837) | yes; see note [^pep13] |
| 201 | 2000-era Final | `8a03f9cf` 2000-08-03 `Draft→Accepted`; `cf52f70c` 2000-09-23 `→Final` | L | [pep-0201.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0201.rst) | yes |
| 204 | 2000-era Rejected | `Created: 14-Jul-2000`; `2ec18ca9` 2000-11-01 `Draft→Rejected` | H, L | [pep-0204.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0204.rst) | yes |
| 245 | rejection committed late | `03c79fc1` 2006-04-06 "Somehow this rejection wasn't checked in." | C | [03c79fc1](https://github.com/python/peps/commit/03c79fc1fb908cefa9b2147190a8da127c7250c1) | commit date yes; it is not the decision date (§2.7) |
| 250 | old header with `Version $Revision$` | `723eab04` 2001-04-18 adds it as Draft; `1a638d1d` 2001-08-14 `Draft→Final` | C | [1a638d1d](https://github.com/python/peps/commit/1a638d1d201afdec8af86d8cab034c641e079cb4) | yes (was dated to the first commit before the fix) |
| 357 | old header with `Last Modified:` | `4ab4d33c` 2006-02-09 Draft; Accepted, back to Draft ("Oops"); `9fab3b64` 2006-03-07 "Accept and finalize PEP 357" | C | [9fab3b64](https://github.com/python/peps/commit/9fab3b64b4f4cf0c03e1a4a73d89010173b7db51) | yes (was dated to the first commit before the fix) |
| 404 | content swapped with PEP 405 | today's PEP 404 text entered `pep-0405.txt` in `0c3b3b07` 2011-11-09 already `Final`, then moved by the swap `f15f4394` 2011-11-13 | C | [0c3b3b07](https://github.com/python/peps/commit/0c3b3b07e95049740d4e1990ed6e4f3148d8bb31), [f15f4394](https://github.com/python/peps/commit/f15f43943fa8318e95cece58005d3fd032855323) | decision yes (was a 2016 formatting commit before the fix); the first-commit date comes from the other file in the swap |
| 418 | parallel Mercurial branches | `5612dc3c` 2012-04-29 "Accept PEP 418" `Draft→Accepted` | C | [5612dc3c](https://github.com/python/peps/commit/5612dc3c3df92a631fe1ecc94a569df5f4353fe9) | yes (was two days late before the fix) |
| 458 | Accepted-not-Final, Deferred in between | `Created: 27-Sep-2013`; `4751318c` 2020-02-15 `Draft→Accepted` | H, L | [pep-0458.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0458.rst) | yes |
| 484 | Accepted→Provisional→Final, delegate | `768662f9` 2015-05-22T19:00-07:00 "accepted by BDFL-Delegate"; `6c980148` 2022-03-04 `Provisional→Final` | L | [pep-0484.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0484.rst) | yes |
| 501 | Withdrawn after years Deferred | `8ae21fff` 2024-10-19 `Draft→Withdrawn`, Deferred 2015–2024 | L | [pep-0501.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0501.rst) | yes |
| 572 | accepted on the eve of the BDFL's resignation | `8846efd6` "PEP 572: Acceptance" 2018-07-11T17:54-07:00 | C | [8846efd6](https://github.com/python/peps/commit/8846efd623531c0c50ff417800235ce92dc1d51c) | yes (era was wrong before the time-zone fix) |
| 618 | the PEP traced in Part 3 | `f95ed1c2` 2020-06-17T15:34-07:00 "PEP 618: Accepted!"; `77462fe1` 2020-06-23T17:11-07:00 "Accepted -> Final" | C | [f95ed1c2](https://github.com/python/peps/commit/f95ed1c22eb8e22e7224f2a0379b685c40b87dd1), [77462fe1](https://github.com/python/peps/commit/77462fe146bf137268e3255c918c3aa767242f01) | yes; see note [^pep618] |
| 622 | Superseded, many authors | `0c87b5a0` 2020-10-01T17:04-07:00 `Draft→Superseded`; six names in `Author` | H, L | [pep-0622.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0622.rst) | yes |
| 734 | Final via an SC deferral | `80899353` 2025-06-06 `Deferred→Accepted`; `Resolution` 05-Jun-2025 | H, L | [pep-0734.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0734.rst) | yes (commit one day after the decision) |
| 820 | `Resolution` before `Created` | `Resolution: 23-Apr-2025`, `Created: 19-Dec-2025`; acceptance `d9c120f6` 2026-04-29 | H, L | [pep-0820.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0820.rst) | yes; the year typo in the source is logged and excluded from resolution measures |
| 838 | recent Draft with a Sponsor | `Created: 15-Jul-2026`; first commit `a5d411b7` 2026-07-16 | H, L | [pep-0838.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0838.rst) | yes |
| 3120 | renumbered from `pep-3142.txt` | `3c28c514` "Add PEP 3142" 2007-04-27; `c91f1215` 2007-05-10 `→Accepted` | L | [pep-3120.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3120.rst) | yes |
| 3136 | Rejected by the BDFL | `3a1300c5` 2007-07-18 "Reject PEP 3136." | H, L | [pep-3136.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3136.rst) | yes |
| 3150 | Deferred, status flip-flops | first commit 2010-07-20 already `Deferred`; `36006c87` 2012-09-05 `Withdrawn→Deferred` | L | [pep-3150.rst](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-3150.rst) | yes |
| 8016 | governance vote | `5bd92c74` 2018-12-17 "Accept PEP 8016 and reject other governance proposals" | H, L | [5bd92c74](https://github.com/python/peps/commit/5bd92c746b7a338afc841e5a996ebe383f3d5e32) | yes |
| 8100 | Active→Final relabel | `5bdec964` "Meta: Add a governance topic" 2023-02-02 `Active→Final` | C | [5bdec964](https://github.com/python/peps/commit/5bdec964dafe1f7d63f17822171eace92190d60f) | yes (flag correct: a relabel, not a decision) |

[^pep13]: PEP 13 shows 0 authors because its `Author` header names a group ("The Python core
    team and community"), which the rule `people_group_author_excluded` keeps out of person
    counts. Its "decision commit" is the 2018-08-25 placeholder commit that added the file with
    `Status: Active` during the interregnum; the `Created` header (16-Dec-2018) was set later,
    when PEP 8016's text became PEP 13. Active is not a decision status, so PEP 13 is in no
    outcome rate, and as "decided at first commit" it is in no time measure. The era label is
    therefore a property of the record, not a governance event.

[^pep618]: The pipeline dates the Final status 2020-06-23, the committer's local date. Part 3
    gives 2020-06-24 for the same commit because its stage table uses UTC dates.

Status, Type, `Created` and author counts matched in every case. The first round of checks found
wrong decision dates for PEPs 250, 357, 404 and 418 and a wrong era for PEP 572; those were
parser, ordering, file-swap and time-zone defects. They were fixed (the cleaning rules
`headers_non_header_lines_skipped`, `history_topo_order_differs_from_dates`, `history_file_swaps`
and local-time dates) and the rows above show the values after the fix.

**Recounts.** I also recounted the corpus with commands independent of the pipeline:

| Quantity | Independent command (from the repository root) | Raw | Pipeline |
|---|---|---:|---:|
| PEP files | `git -C data/peps ls-tree -r --name-only $P \| grep -cE '^peps/pep-[0-9]{4}\.rst$'` | 748 | 748<!-- n:corpus.pep_files --> |
| Final / Rejected / Withdrawn / Draft | `Status:` lines of each file's header (`git cat-file --batch` over the tree, then `awk` up to the first blank line) | 375 / 131 / 74 / 56 | 375<!-- n:outcomes.count.Final --> / 131<!-- n:outcomes.count.Rejected --> / 74<!-- n:outcomes.count.Withdrawn --> / 56<!-- n:outcomes.count.Draft --> |
| Active / Deferred / Superseded / Accepted / Provisional | same | 38 / 35 / 25 / 12 / 1 | 38<!-- n:outcomes.count.Active --> / 35<!-- n:outcomes.count.Deferred --> / 25<!-- n:outcomes.count.Superseded --> / 12<!-- n:outcomes.count.Accepted --> / 1<!-- n:outcomes.count.Provisional --> |
| Distinct authors / author credits | own parser of `Author` headers (unfold, drop addresses, split, fold case and accents) | 370 / 1166 | 370<!-- n:participation.authors.people --> / 1166<!-- n:participation.authors.credits --> |
| Multi-author PEPs | same parser | 232 | 232<!-- n:participation.authors.multi_author_peps --> |
| PEPs once `.txt`, renamed to `.rst` | `git -C data/peps log $P -M --diff-filter=R --name-status --format=` filtered for `.txt`→`.rst` | 436 | 436<!-- n:cleaning.history_txt_to_rst --> |
| Decisions per era add up to all decided | sum of the era rows | 348<!-- n:era_decisions.bdfl.decisions --> + 9<!-- n:era_decisions.interregnum.decisions --> + 236<!-- n:era_decisions.steering_council.decisions --> | 593<!-- n:outcomes.all.decided --> |

An independent re-derivation of every PEP's history (linking files by number instead of by
rename) reproduced the Rejected and Withdrawn medians exactly
(334<!-- n:time.created_to_decision.Rejected.median --> and
832<!-- n:time.created_to_decision.Withdrawn.median --> days); the only Accepted/Final differences
were the defects listed above. Two full runs from an empty `output/` produce byte-identical files.

### 2.7 Numbers we trust least, and why

We trust the **counts** most: status counts and distinct authors match an independent recount
exactly (§2.6). Trust falls the more a number depends on the git history, and most of all when it
compares periods. Ranked from least trusted:

1. **Time to acceptance, and its rise from the BDFL era to the SC era.** The median of
   147<!-- n:time.created_to_decision.Accepted_Final.median --> days ends at the commit that set
   the status, not at the moment the decision-maker spoke. Where both exist, they agree: the
   commit lands within a week of the `Resolution` date in
   57<!-- n:time.resolution_vs_commit.within_7d --> of
   69<!-- n:time.resolution_vs_commit.n --> PEPs. But dated `Resolution` headers exist only for
   recent PEPs (process-change row 6b). For old PEPs the status was sometimes updated years later
   (PEP 245 in §2.6, and sweeps such as the
   6<!-- n:cleaning.time_batch_status_commits --> batch commits). The era comparison
   (116<!-- n:era_decisions.bdfl.time_Accepted_Final_median_days --> →
   170<!-- n:era_decisions.steering_council.time_Accepted_Final_median_days --> days) also
   depends on how disciplined the record-keeping was in each era, so it says as much about the
   records as about decision speed.
2. **The fall in the "no" rate for newer cohorts.** By `Created`,
   21.3%<!-- n:eras_by_created.steering_council.open_pct --> of SC-era PEPs
   (57<!-- n:eras_by_created.steering_council.open -->) are still open, against
   7.3%<!-- n:eras_by_created.bdfl.open_pct --> of BDFL-era PEPs. Rejection and withdrawal take
   longer than acceptance (§2.2), so open PEPs are more likely to end as "no". The SC cohort's
   24.7%<!-- n:eras_by_created.steering_council.no_pct --> could end anywhere between
   19%<!-- n:eras_by_created.steering_council.no_pct_if_open_all_yes --> and
   42.1%<!-- n:eras_by_created.steering_council.no_pct_if_open_all_no -->; the BDFL cohort's range
   is 35.7%<!-- n:eras_by_created.bdfl.no_pct_if_open_all_yes --> to 43.7%<!-- n:eras_by_created.bdfl.no_pct_if_open_all_no -->.
   The ranges overlap, so the cohort data cannot show that proposals became more likely to
   succeed.
3. **Time to withdrawal.** The median of 832<!-- n:time.created_to_decision.Withdrawn.median -->
   days mostly measures how long a proposal sat dormant, often Deferred, before someone cleaned it
   up (PEP 501 in §2.6). 13<!-- n:era_decisions.steering_council.created_in_bdfl_era.Withdrawn --> of the
   31<!-- n:era_decisions.steering_council.withdrawn --> SC-era withdrawals
   (41.9%<!-- n:era_decisions.steering_council.created_in_bdfl_era.Withdrawn_pct -->) concern PEPs
   created under the BDFL ([§2.4 (a)](#24-change-over-time-at-the-process-change-points)), so the
   era medians (1000<!-- n:era_decisions.bdfl.time_Withdrawn_median_days --> →
   631<!-- n:era_decisions.steering_council.time_Withdrawn_median_days --> days) describe the
   backlog, not either decision body.
4. **Rejected vs Withdrawn in the early years.** PEP 1 listed Withdrawn only on 2007-06-19, in a
   commit titled "Add the missing 'Withdrawn' status as acceptable"
   ([commit 7eb1a2d8](https://github.com/python/peps/commit/7eb1a2d8bb33e2740fc67d94bd7d79bdaaec60d7);
   process-change row 4), but the status was already in use: the first PEP to become Withdrawn
   is PEP 346<!-- n:withdrawn.first_use_pep --> on 2005-05-28<!-- n:withdrawn.first_use_date -->,
   and 14<!-- n:withdrawn.peps_withdrawn_before_pep1_listing --> PEPs became Withdrawn before
   PEP 1 listed it. Only rejections decided before the first use, 12<!-- n:withdrawn.rejected_before_first_use -->
   PEPs, could not have been recorded as withdrawals; 53<!-- n:withdrawn.rejected_before_pep1_listing -->
   rejections predate the PEP 1 listing, but most of them fall after the status was in practice
   available. The BDFL-era rejection share (25%<!-- n:era_decisions.bdfl.rejected_pct -->) is an
   upper bound only to that small extent, so relabelling explains little of the drop to
   16.1%<!-- n:era_decisions.steering_council.rejected_pct -->.
5. **Venue shares before 2022.** The venue comes from URLs in headers at the pinned commit.
   Linked `Post-History` entries were required only from 2022 (row 19b) and were back-filled for
   some older PEPs only, so early mailing-list shares (for example
   0%<!-- n:venue_by_year.2000.mailing_list_pct --> in 2000) undercount real list discussion.
6. **Concentration across periods.** The Gini coefficient
   (0.555<!-- n:participation.authors.gini --> overall) is computed over people who wrote at least
   one PEP, so it measures inequality among authors, not openness to outsiders. Periods differ in
   length, and a longer window collects more repeat authors, so the drop from
   0.546<!-- n:eras_by_created.bdfl.gini --> (BDFL era) to
   0.454<!-- n:eras_by_created.steering_council.gini --> (SC era) is partly a window effect.
   Aliases are merged conservatively; a person who used two unrelated names would count twice.
7. **The sponsor share as a measure of outside authorship.** `Sponsor` is absent when a core
   developer co-authors, so 41%<!-- n:sponsor_rule_split.after_sponsor_rule.sponsor_pct --> is a
   proxy for "no core developer among the authors" only if authors follow that header rule. The
   data contain no list of core developers to check it.
8. **The interregnum.** 9<!-- n:era_decisions.interregnum.decisions --> decisions, of which
   7<!-- n:era_decisions.interregnum.governance_vote --> were one governance vote. It is a list
   of events, not a rate.
9. **`Created` as the start date.** It is typed by the author. For
   106<!-- n:cleaning.dates_first_commit_over_30d_after_created --> PEPs the first commit came more
   than a month later (drafted elsewhere); for 16<!-- n:cleaning.dates_created_after_first_commit -->
   it is later than the first commit (reset on rewrite or renumbering). Medians from the first
   commit are shorter but keep the same order of outcomes (§2.2).
10. **The delegate share across the BDFL/council boundary.** The `BDFL-Delegate` header was only
    introduced in 2012 (process-change row 8). An era comparison that ignores this
    (11.8%<!-- n:era_decisions.bdfl.with_delegate_pct --> →
    28.4%<!-- n:era_decisions.steering_council.with_delegate_pct -->) suggests a rise in
    delegation that did not happen; against the late BDFL years
    (31.5%<!-- n:delegate_by_period.bdfl_after_delegate_header.with_delegate_pct -->) the council
    rate is flat ([§2.4 (a)](#24-change-over-time-at-the-process-change-points)). Decisions before
    2012 may also have been delegated informally without any header.

## Part 3: Tracing one change

All links into python/peps are permalinks to the pinned commit
`af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58`; history was read with
`git log af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58 --follow -- peps/pep-0618.rst`.
People are identified by their role in this change, not by name.

### 3.1 Choosing the proposal

I compared three Standards Track PEPs that are `Final` at the pinned commit, were decided
after the 2019 switch to Steering Council governance, and were implemented on GitHub.

| Candidate | Decision record | Implementation trail | Release record | Verdict |
|---|---|---|---|---|
| [PEP 616](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0616.rst) (`str.removeprefix()`/`removesuffix()`, Python 3.9) | No `Resolution` header and no `Discussions-To` header; the acceptance is only visible in a PEP commit message | One PR, linked from the PEP | 3.9 What's New | Status was set to Final only in 2022, in [a later commit](https://github.com/python/peps/commit/4577e0d6b4ac5b11dff04215b2e66ab73831a352), so the trail has a gap |
| [PEP 604](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0604.rst) (`X \| Y` union types, Python 3.10) | No `Resolution` header; discussion on a mailing list that is now closed; the delegate was replaced during the process | Several implementation PRs | 3.10 What's New | Status was set to Final only in 2024, in [a later commit](https://github.com/python/peps/commit/908d90ab5c2d85f68eae91786b3747623e3da6d4); the trail is long and spread out |
| [PEP 618](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst) (`zip(..., strict=True)`, Python 3.10) | `Resolution` header links straight to the acceptance message; the delegate is recorded in the header | One implementation PR, cited by the PEP, plus one documentation PR | 3.10 What's New, changelog and release page | **Chosen** |

I chose **PEP 618, "Add Optional Length-Checking To zip"**. Every stage has a primary
record: the idea's first post, the PEP's submission PR, two announced draft rounds, a
`Resolution` link, separate Accepted and Final commits, a tracker issue, the merge
commit, and release notes. The change itself is also small: one keyword argument on the
built-in `zip()`.

Starting point (headers at the pinned commit): `Author`, `Sponsor`, `BDFL-Delegate`,
`Status: Final`, `Python-Version: 3.10`, `Post-History: 01-May-2020, 10-May-2020,
16-Jun-2020`, and `Resolution:` pointing to a python-dev archive message. There is no
`Discussions-To` header.

### 3.2 Stage table

| # | Date (UTC) | What happened | Roles | Evidence |
|---|---|---|---|---|
| 1 | 2020-04-20 | First public proposal. The post "zip(x, y, z, strict=True)" on python-ideas suggests that `strict=True` make `zip` raise when the iterables are not exhausted together. The PEP credits this post with the idea and the name. | Idea originator (community member); python-ideas participants | [python-ideas message](https://mail.python.org/archives/list/python-ideas@python.org/message/6GFUADSQ5JTF7W7OGWF7XF2NH2XUTUQM/); [thread view](https://mail.python.org/archives/list/python-ideas@python.org/thread/6GFUADSQ5JTF7W7OGWF7XF2NH2XUTUQM/); [credit in PEP 618, L93-L98](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L93-L98) |
| 1b | 2020-04-21 | The future PEP author opens bpo-40353, "Add an optional 'strict' check to zip", before any PEP exists. It was later closed as a duplicate of bpo-40636. | Future PEP author | [gh-84533 (migrated bpo-40353)](https://github.com/python/cpython/issues/84533) |
| 2 | 2020-05-01 | PEP submission. PR #1389 adds `pep-0618.rst` with `Status: Draft`. The description says the change "shouldn't normally require a PEP" but the thread "was controversial enough" to justify one, and thanks the sponsor. A core developer with merge rights on python/peps merged it the same day. | Author (champion); sponsor (core developer); merging core developer | [PR python/peps#1389](https://github.com/python/peps/pull/1389); [commit 11b2de41…](https://github.com/python/peps/commit/11b2de41a7eeb64897494a781274099afcee1102) |
| 3a | 2020-05-01 | Discussion round 1. The author announces the first draft on python-ideas ("I have pushed a first draft of PEP 618"). This is the first `Post-History` date. | Author; python-ideas participants | [python-ideas message](https://mail.python.org/archives/list/python-ideas@python.org/message/ZBB5L2I45PNLTRW7CCV4FDJO5DB7M5UT/); [thread](https://mail.python.org/archives/list/python-ideas@python.org/thread/ZBB5L2I45PNLTRW7CCV4FDJO5DB7M5UT/) |
| 3b | 2020-05-10 | Discussion round 2. "Second Draft" PR #1399, based on feedback from python-ideas. The author then announces it on python-dev ("I have pushed a second draft of PEP 618"). This is the second `Post-History` date. | Author; python-dev participants (core developers and others) | [PR python/peps#1399](https://github.com/python/peps/pull/1399); [commit 17a0d398…](https://github.com/python/peps/commit/17a0d398102fe484231052ccf6d8881e09538cf9); [python-dev message](https://mail.python.org/archives/list/python-dev@python.org/message/6HTDN4L5PFMOYMUXLTZCGGJYDYMHJGHC/) |
| 3c | 2020-05-15 | A second core developer opens bpo-40636, "Provide a strict form of zip (PEP-618) requiring same length inputs", to track a possible implementation while the PEP is still under discussion. This issue later collects every implementation PR. | Core developer (tracker); author (assignee) | [gh-84816 (migrated bpo-40636)](https://github.com/python/cpython/issues/84816) |
| 3d | 2020-06-14 | "Third Draft" PR #1429 adds the `BDFL-Delegate:` header. The author thanks the idea originator and the future delegate "for pushing me to finish this after the feature-freeze passed". Python 3.9's feature freeze (beta 1) had been on 2020-05-18 ([PEP 596, L54-L55](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0596.rst?plain=1#L54-L55)), so the target became 3.10. | Author; volunteer PEP-Delegate (core developer); sponsor (cc'd) | [PR python/peps#1429](https://github.com/python/peps/pull/1429); [commit 7a94c3e3…](https://github.com/python/peps/commit/7a94c3e3769f5fb6b6242f1852e916684dc0b4ba) |
| 4 | 2020-06-16 | Decision. On python-dev, "Accepting PEP 618: zip(strict=True)": "I am hereby accepting PEP 618." The delegate writes that he "volunteered to be PEP-Delegate (the new term for the outdated BDFL-Delegate)" and that "the SC has approved me for this role". This message is the PEP's `Resolution`. | PEP-Delegate (decision-maker, approved by the Steering Council) | [python-dev message (Resolution)](https://mail.python.org/archives/list/python-dev@python.org/message/NLWB7FVJGMBBMCF4P3ZKUIE53JPDOWJ3/) |
| 5a | 2020-06-17 | Status → Accepted. PR #1435, "PEP 618: Accepted!", changes `Status: Draft` to `Accepted`, fills in `Resolution:` and adds `16-Jun-2020` to `Post-History`. The delegate merged it. | Author; PEP-Delegate (merger) | [PR python/peps#1435](https://github.com/python/peps/pull/1435); [commit f95ed1c2…](https://github.com/python/peps/commit/f95ed1c22eb8e22e7224f2a0379b685c40b87dd1) |
| 6a | 2020-06-16 → 2020-06-19 | Implementation. PR #20921, "bpo-40636: PEP 618 implementation", comes from the author's `zip-strict` branch. The delegate opened the PR on the author's behalf; after accepting the PEP he commented "I accepted the PEP" and asked for a bpo number and a NEWS entry. A third core developer requested changes (What's New entry, `versionchanged` markup), later approved, and merged it on 2020-06-19. The squash commit `310f6aa7…` changes `Python/bltinmodule.c`, `Lib/test/test_builtin.py` and adds a NEWS entry. Its message says "Patch by" the author and credits the author and the idea originator as co-authors. | Implementer (PEP author); PEP-Delegate (opened the PR, reviewer); reviewing and merging core developer; idea originator (tests, review) | [PR python/cpython#20921](https://github.com/python/cpython/pull/20921); [commit 310f6aa7…](https://github.com/python/cpython/commit/310f6aa7db8dd48952ed718111ce0f016b1c8ef9) |
| 6b | 2020-06-18 → 2020-06-19 | Documentation. PR #20961, "bpo-40636: Documentation for zip-strict", opened by the idea originator and merged by the delegate. It updates `Doc/library/functions.rst` and `Doc/whatsnew/3.10.rst`. | Idea originator (documentation author); PEP-Delegate (merger) | [PR python/cpython#20961](https://github.com/python/cpython/pull/20961) |
| 5b | 2020-06-24 | Status → Final. PR #1458 ("PEP 618: Final", commit "Accepted -> Final") changes `Status: Accepted` to `Final`. The tracker issue bpo-40636 was closed the same day. | Author; PEP-Delegate (merger) | [PR python/peps#1458](https://github.com/python/peps/pull/1458); [commit 77462fe1…](https://github.com/python/peps/commit/77462fe146bf137268e3255c918c3aa767242f01); [gh-84816](https://github.com/python/cpython/issues/84816) |
| 7a | 2020-10-05 | First pre-release with the feature: Python 3.10.0 alpha 1. Its changelog section lists "bpo-40636: zip() now supports PEP 618's strict parameter, which raises a ValueError if the arguments are exhausted at different lengths." | Release manager for 3.10 ([PEP 619, L22-L24](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L22-L24)) | [3.10 changelog, "Python 3.10.0 alpha 1"](https://docs.python.org/3.10/whatsnew/changelog.html#python-3-10-0-alpha-1); [PEP 619 schedule, L45](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L45) |
| 7b | 2021-10-04 | First stable release: Python 3.10.0. The release page lists "PEP 618 -- Add Optional Length-Checking To zip" among the major new features. What's New in 3.10 lists PEP 618 in its summary and, under "Other Language Changes", says "The zip() function now has an optional strict flag, used to require that all the iterables have an equal length." | Release manager; end users (affected without a formal role) | [Python 3.10.0 release page](https://www.python.org/downloads/release/python-3100/); [What's New in Python 3.10, Other Language Changes](https://docs.python.org/3.10/whatsnew/3.10.html#other-language-changes); [PEP 619 schedule, L59](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L59) |
| 8a | 2021-01-05 | Follow-up fix under the same issue. PR #24109, "bpo-40636: Remove overly-strict zip pickling tests", merged by the author. | Author (now merging himself) | [PR python/cpython#24109](https://github.com/python/cpython/pull/24109) |
| 8b | 2024-05-30 → 2024-11-04 | Follow-up feature without a new PEP. gh-119793, "Add a 'strict' option for map()", cites "the same reasoning that motivated the strict option for zip()". PR #120471 was merged by a core developer, and What's New in 3.14 records that `map()` "now has an optional keyword-only strict flag like zip()". PEP 618 had said that such a change to `map` "should not require its own PEP". | Issue author and implementer (contributors); merging core developer | [gh-119793](https://github.com/python/cpython/issues/119793); [PR python/cpython#120471](https://github.com/python/cpython/pull/120471); [What's New in 3.14, Built-ins](https://docs.python.org/3.14/whatsnew/3.14.html#built-ins); [PEP 618, L311-L322](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L311-L322) |

The table is in process order. Rows 5b and 6b are placed by stage, so their dates are not strictly in sequence.

### 3.3 Narrative

**Idea (April 2020).** The change started as a post on the python-ideas mailing list by a
community member who held no formal role. The PEP credits this post with both the idea and
the name `strict`. It also notes that the thread drew "over 100 replies" and that the
alternative name `equal` had similar support
([PEP 618, L93-L98](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L93-L98)).
The next day, the eventual author opened a bpo feature request. So the issue tracker held
a record of the feature before any PEP existed.

**Writing the PEP (May 2020).** The author was not the sponsor. A core developer is named
in the `Sponsor:` header and is thanked in the submission PR. The PR description says the
author chose to write a PEP because the discussion was controversial, not because the
change was large. The draft went through three versions, each landed as a PR in
python/peps. The first was announced on python-ideas and the second on python-dev. Those
announcement dates are the `Post-History` entries. Meanwhile another core developer opened
the tracker issue that later grouped all implementation PRs.

**Decision (June 2020).** The 3.9 feature freeze passed on 2020-05-18 with no decision. The
third draft (2020-06-14) recorded a core developer as `BDFL-Delegate`. This was the
former BDFL, who had volunteered for the role. Two days later he announced acceptance on
python-dev and said the Steering Council had approved him as PEP-Delegate. The
`Resolution` header links to that message. The `Status` changed to `Accepted` in a separate
PR the next day.

**Implementation (June 2020).** The C implementation already existed as a draft branch by the
author, which the PEP cites as its reference implementation
([PEP 618, L124-L128](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0618.rst?plain=1#L124-L128)).
Code review was done by a third core developer, who requested changes before approving
and merging. This is the quality gate between "accepted" and "in the main branch".
Documentation came separately from the original idea proposer and was merged by the
delegate. With the code in the main branch, the author moved the PEP to `Final`.

**Release (October 2020 to October 2021).** Users could first try the feature in 3.10.0 alpha 1
(2020-10-05). It reached a stable release with 3.10.0 (2021-10-04), under the release
manager named in PEP 619. Fixes and follow-up work continued under the same tracker
issue. In 2024, the `map()` extension anticipated by the PEP shipped in 3.14 without a
PEP of its own.

### 3.4 How this case matches or departs from the documented process

PEP 1 and PEP 13 are cited at the pinned commit. Note that PEP 1 has been revised since
2020, so where the wording at the time matters I also link the commit that changed it.

**Where it matches**

- *Idea vetted in public first.* PEP 1 asks the champion to test whether an idea is
  "PEP-able" in a public ideas venue before writing a draft
  ([PEP 1, L120-L157](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L120-L157)).
  That happened here (stage 1). In 2020 the venue was the python-ideas list. PEP 1 now
  points to the Discourse Ideas category
  ([commit b18ca66c…](https://github.com/python/peps/commit/b18ca66cb5bcbad28b938752fc650839a1cce63d)).
- *Sponsor for a non-core author.* A sponsor from the core team is required and recorded in
  the `Sponsor:` header
  ([PEP 1, L160-L180](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L160-L180)).
  This matches the header and the submission PR (stage 2).
- *Submission via GitHub PR, draft status.* Matches
  ([PEP 1, L183-L190](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L183-L190)).
- *Delegated authority.* PEP 13 gives the Steering Council the power to "Accept or reject
  PEPs" and to "Delegate parts of their authority"
  ([PEP 13, L67-L80](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0013.rst?plain=1#L67-L80)).
  PEP 1 lets a suitably experienced core developer volunteer as PEP-Delegate, subject to
  Council approval
  ([PEP 1, L346-L351](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L346-L351);
  [L365-L374](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L365-L374)).
  The acceptance message describes this sequence (stage 4). The Council itself never ruled
  on the PEP.
- *Resolution recorded.* PEP 1 requires the `Resolution` header to link to the decision
  post
  ([PEP 1, L446-L449](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L446-L449)).
  The Accepted commit did this (stage 5a).
- *Final means implemented in the main repository.* PEP 1 says the status becomes "Final"
  when the reference implementation is "complete and incorporated into the main source
  code repository"
  ([PEP 1, L416-L418](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L416-L418)).
  The Final PR (2020-06-24) came after the merge (2020-06-19) and closed the loop quickly.

**Where it departs, or where the documentation is silent**

- *A PEP that "shouldn't normally require a PEP".* PEP 1 says most enhancements do not
  need a PEP
  ([PEP 1, L126-L127](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L126-L127)).
  The author wrote one only because the ideas thread was contentious (stage 2). In this
  case the PEP served to settle a long debate, not to specify a large change. The `map()`
  follow-up later shipped through an ordinary issue and PR (stage 8b).
- *Discussion venue and headers.* PEP 1 now expects one canonical thread linked from
  `Discussions-To`, with a new `Post-History` entry for each new thread
  ([PEP 1, L270-L328](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L270-L328)).
  PEP 618 has no `Discussions-To` header. Its discussion moved from python-ideas to
  python-dev, and `Post-History` holds dates only. The decision was announced on
  python-dev. PEP 1 now names the Discourse PEPs category for pronouncements
  ([PEP 1, L412-L414](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L412-L414)).
  These differences come from the 2020 rules, which PEP 1 later replaced
  ([commit b18ca66c…](https://github.com/python/peps/commit/b18ca66cb5bcbad28b938752fc650839a1cce63d)),
  not from a breach of them.
- *Terminology lag.* The header still says `BDFL-Delegate`. The delegate already called it
  "outdated" in the acceptance message. PEP 1 switched to "PEP-Delegate" only in October
  2020 ([commit a169cac7…](https://github.com/python/peps/commit/a169cac7d59498d3b1d8e611756eac973d0bf402)),
  and today it treats the old name as an alias
  ([PEP 1, L357-L363](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L357-L363)).
- *Concentrated roles.* PEP 1 describes separate roles: author, sponsor, PEP editors,
  delegate and implementers. In this case one core developer encouraged the author to
  finish the PEP (stage 3d), became its delegate, accepted it, merged four of its
  python/peps PRs (#1399, #1429, #1435, #1458), opened the implementation PR on the author's behalf and merged the docs
  PR. The PR thread shows he called this workflow "unusual". Independent review came from
  a different core developer, who requested changes on the implementation and merged it.
  PEP 1 does not forbid this overlap. Its only listed conflict-of-interest example concerns
  delegate and submitter working for the same organisation
  ([PEP 1, L373-L381](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0001.rst?plain=1#L373-L381)).
  Still, decision power here sat with one person, more than the multi-role description
  suggests.
- *Implementation before acceptance.* PEP 1 orders the steps as accept, then complete the
  reference implementation. Here the tracker issue (stage 3c) and the implementation branch
  already existed before the decision. Acceptance and the merge were days apart.
- *"Final" is not "released".* PEP 1 ties `Final` to the main repository, not to a release.
  PEP 618 was `Final` in June 2020, but users first got it in a pre-release (October 2020)
  and a stable release (October 2021). The cadence is set by the release schedule
  ([PEP 619, L45-L59](https://github.com/python/peps/blob/af21ad1e51fe60aaa3fa2f48392ab4cecfd5fd58/peps/pep-0619.rst?plain=1#L45-L59)),
  which the release manager owns, not by the PEP process. Missing the 3.9 feature freeze
  (stage 3d) cost the feature a whole release cycle.

## Part 4: Interpretation

This part argues from the evidence above. Each claim names the section, table or link it rests
on. Words such as *role*, *quality gate*, *cadence* and *definition of done* are used only to
describe what the evidence shows, not to map the project onto a framework.

### 4.1 Where decision-making power actually sits

**On paper, power sits in one place and flows down.** The core team elects the Steering
Council, the council has "final authority" over PEPs, and it may hand single PEPs to a
PEP-Delegate or whole areas to the Typing and Packaging Councils
([§1.4](#14-who-decides-and-where-that-authority-comes-from)). Editors are explicitly kept out of
merit decisions ([§1.3](#13-who-supports-or-champions-a-proposal)).

**In practice, power has been shared with delegates since 2012, by a small group, and the
2019 change did not widen it.**

- *Delegation predates the council and did not grow under it.* PEP 13 tells the council to use
  its powers "as little as possible" and to prefer a standard process
  ([§1.4](#14-who-decides-and-where-that-authority-comes-from)), which reads like a push towards
  delegation. The data show that delegation had already been formalised under the BDFL in 2012:
  31.5%<!-- n:delegate_by_period.bdfl_after_delegate_header.with_delegate_pct --> of late-BDFL
  decisions name a delegate, against
  28.4%<!-- n:delegate_by_period.steering_council.with_delegate_pct --> under the council
  ([§2.4 (a)](#24-change-over-time-at-the-process-change-points)). The documents present the 2019
  model as a new distribution of power; for single PEPs it continued an existing practice.
  71.6%<!-- n:delegate_by_period.steering_council.no_delegate_pct --> of council-era decisions name
  no delegate, so the council (or an unrecorded decider) remains the usual decision-maker.
- *The delegate role is concentrated.* 31<!-- n:participation.delegates.people --> people have
  ever been named as delegate, and the five most frequent cover
  60.3%<!-- n:participation.delegates.top5_pep_coverage_pct --> of delegated PEPs; the five most
  active authors appear on only 26.7%<!-- n:participation.authors.top5_pep_coverage_pct --> of
  PEPs ([§2.3](#23-participation), concentration table). Deciding is much more concentrated than
  proposing.
- *Roles collapse onto one person in individual cases.* In the traced PEP 618, one core
  developer encouraged the author, became the delegate, accepted the PEP, merged four of its
  PEP-repository pull requests and opened the implementation pull request; independent review
  came only at the code-merge step
  ([§3.4, "Concentrated roles"](#34-how-this-case-matches-or-departs-from-the-documented-process)).
  PEP 1 lists separate roles but does not forbid this overlap.
- *Agenda-setting is concentrated too.* More than half of all authors wrote a single PEP
  (54.3%<!-- n:participation.authors.single_pep_people_pct -->), while the 20 most active
  authors appear on 48.5%<!-- n:participation.authors.top20_pep_coverage_pct --> of all PEPs
  ([§2.3](#23-participation)). Who decides which questions are asked is a small, stable group.
- *Editors' power is not visible in this data.* Their documented gate is over publication
  ([§1.3](#13-who-supports-or-champions-a-proposal)), and proposals they turn away never enter the
  repository. The headers record no editor decisions, so this analysis cannot measure that power
  (see §4.5).

The ultimate source of authority is a closed electorate: only core team members vote for the
council and admit new members ([§1.4](#14-who-decides-and-where-that-authority-comes-from),
[§1.7](#17-who-is-affected-without-a-formal-role)). Power is therefore *delegated outward* from a
self-selecting core, not *granted upward* by the people affected.

### 4.2 How open the process is in practice

**The documents say anyone may propose, then add a gate.** Since 2019 an author who is not a core
developer needs a sponsor, and the editors' checklist treats this as an entry check
([§1.2](#12-who-may-propose-a-change)). The commit that introduced the rule describes the sponsor
as someone who gives "guidance ... (somewhat acting like mentor)" and who "deems the PEP ready
for submission"
([commit c58d32c3](https://github.com/python/peps/commit/c58d32c33bd06eb386d3f33963a1434510528f68)):
a mentor and a gate in one role.

**The data show that the gate is crossed often and did not shrink the inflow of newcomers.**

- After the rule, 41%<!-- n:sponsor_rule_split.after_sponsor_rule.sponsor_pct --> of new PEPs name a
  sponsor, which by PEP 1's header convention means no author is a core developer
  ([§2.4 (b)](#24-change-over-time-at-the-process-change-points)). A large part of the proposals
  that reach the repository come from outside the core team.
- For newcomers the sponsor is now the normal door: among debut PEPs, the share naming a sponsor
  rose from 0.6%<!-- n:sponsor_rule_split.before_sponsor_rule.debut_sponsor_pct --> to
  63.5%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_sponsor_pct -->
  ([§2.4 (b)](#24-change-over-time-at-the-process-change-points)); the "before" value is near
  zero because the `Sponsor` header did not exist before 2019-03-04. The gate is real for them,
  and it is passed.
- Debut PEPs, those with at least one first-time author, are
  37.2%<!-- n:sponsor_rule_split.before_sponsor_rule.debut_peps_pct --> of PEPs before the rule and
  39.1%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_peps_pct --> after
  ([§2.4 (b)](#24-change-over-time-at-the-process-change-points)). New authors per year in the
  2020s (27<!-- n:by_year.2023.new_authors --> in 2023, 25<!-- n:by_year.2025.new_authors --> in
  2025) are at least as high as in the late BDFL years
  (7<!-- n:by_year.2017.new_authors --> in 2017) ([§2.3](#23-participation), year table).
- Authorship became less concentrated and more collaborative: the top-5 credit share fell from
  24.1%<!-- n:sponsor_rule_split.before_sponsor_rule.top5_credit_share_pct --> to
  14.2%<!-- n:sponsor_rule_split.after_sponsor_rule.top5_credit_share_pct -->, and the mean
  number of authors per PEP rose from
  1.4<!-- n:sponsor_rule_split.before_sponsor_rule.mean_authors_per_pep --> to
  1.8<!-- n:sponsor_rule_split.after_sponsor_rule.mean_authors_per_pep -->
  ([§2.4 (b)](#24-change-over-time-at-the-process-change-points)).
- Discussion moved to a single open forum: after the 2022 switch,
  92.1%<!-- n:venue_split.discourse_official.discourse_pct --> of new PEPs link a Discourse
  thread ([§2.4 (c)](#24-change-over-time-at-the-process-change-points)), matching PEP 1's demand
  for one public thread "so that all interested parties can participate"
  ([§1.5](#15-where-discussion-happens-and-who-takes-part)).

**But openness is measured on survivors.** The repository only contains proposals that already
found a sponsor and passed editorial review. The Developer's Guide warns that "most proposed
changes to Python are rejected" ([§1.2](#12-who-may-propose-a-change)), and much of that filtering
happens in the ideas forum, before a PEP exists, as in PEP 618's long ideas thread
([§3.3](#33-narrative)). The data therefore show that the *gate lets newcomers through at the same
rate as before*, not that *the same share of ideas* gets through. Openness to propose is wide;
openness to decide is narrow (§4.1).

### 4.3 Where the bottlenecks are

1. **Saying "no" is slow.** A median accepted PEP is decided after
   147<!-- n:time.created_to_decision.Accepted_Final.median --> days, a rejected one after
   334<!-- n:time.created_to_decision.Rejected.median -->, a withdrawn one after
   832<!-- n:time.created_to_decision.Withdrawn.median -->, and deferral comes after
   1034<!-- n:time.created_to_decision.Deferred.median --> days ([§2.2](#22-time-to-a-decision)).
   The order holds in every variant. Many proposals that fail are not stopped early; they
   linger until the author gives up. PEP 501 spent years Deferred before it was withdrawn
   ([§2.6](#26-hand-spot-checks)).
2. **A standing backlog of undecided proposals.** 56<!-- n:outcomes.count.Draft --> PEPs are
   Draft and 35<!-- n:outcomes.count.Deferred --> Deferred ([§2.1](#21-outcomes)), and
   54<!-- n:cleaning.history_draft_never_changed --> of the Drafts have never changed status
   ([§2.5](#25-data-cleaning)). Of the PEPs created under the council,
   21.3%<!-- n:eras_by_created.steering_council.open_pct --> are still open
   ([§2.7](#27-numbers-we-trust-least-and-why), item 2). The median open Draft is
   435.5<!-- n:open.age_days.Draft.median --> days old and the median Deferred PEP
   5658<!-- n:open.age_days.Deferred.median --> days ([§2.1](#21-outcomes)), and
   43<!-- n:era_decisions.steering_council.created_in_bdfl_era.decisions --> council-era decisions
   were about PEPs inherited from the BDFL era ([§2.4 (a)](#24-change-over-time-at-the-process-change-points)).
   PEP 1 gives no deadline for a decision;
   Deferred is the only exit for a stalled draft
   ([§1.8](#18-lifecycle-statuses-meanings-and-transitions)).
3. **A narrow pool of deciders.** Delegated decisions rest on few people (§4.1), and PEP 1 says a
   PEP is Deferred if no delegate can be found
   ([§1.4](#14-who-decides-and-where-that-authority-comes-from)). This points to reviewer capacity as a limit, although the
   data cannot test it directly.
4. **The release cadence sets the pace after acceptance.** Acceptance to Final takes a median of
   60<!-- n:time.accepted_to_final.median --> days ([§2.2](#22-time-to-a-decision)), but
   Final is not the same as released. PEP 618 missed the 3.9 feature freeze and reached users a
   whole release cycle later
   ([§3.4](#34-how-this-case-matches-or-departs-from-the-documented-process)). The feature freeze
   acts as a fixed quality gate that the PEP process does not control.
5. **Gates that the data cannot time.** Sponsor search, editor review and the council issue are
   sequential steps ([§1.8](#18-lifecycle-statuses-meanings-and-transitions), workflow), but
   headers do not record when each was passed, so their individual cost is unknown.

### 4.4 Why the process changed when it did, and whether the data moved as intended

**The 2018 change was a shock, not a plan.** The BDFL's resignation message opens: "Now that
PEP 572 is done, I don't ever want to have to fight so hard for a PEP and find that so many
people despise my decisions", and lists "How are PEPs decided" as the first question to settle
([python-committers, 2018-07-12](https://mail.python.org/pipermail/python-committers/2018-July/005664.html)).
The data agree on the timing: PEP 572 was accepted in a commit dated the day before the
resignation ([§2.6](#26-hand-spot-checks)). Governance changed because a single decision-maker
carried the cost of one contested decision alone. The replacement (PEP 8016, chosen by vote)
puts a five-person elected council in that place and tells it to delegate ([§1.4](#14-who-decides-and-where-that-authority-comes-from)).
The sponsor rule (2019-03-04) and the move to Discourse (2022) followed in the reorganisation
that came after ([`docs/process-changes.md`](process-changes.md), rows 16 and 20).

**Did the data move as intended?**

| Change and documented intent | What the data show | Verdict |
|---|---|---|
| Steering Council: use its powers "as little as possible", delegate, prefer a standard process ([§1.4](#14-who-decides-and-where-that-authority-comes-from)) | Delegated share 31.5%<!-- n:delegate_by_period.bdfl_after_delegate_header.with_delegate_pct --> in the late BDFL years (after the delegate header of 2012) and 28.4%<!-- n:delegate_by_period.steering_council.with_delegate_pct --> under the council; delegates concentrated ([§2.4 (a)](#24-change-over-time-at-the-process-change-points), [§2.3](#23-participation)) | Not moved: the council kept the delegation level it inherited, and 71.6%<!-- n:delegate_by_period.steering_council.no_delegate_pct --> of its decisions name no delegate |
| Sponsor as mentor and readiness check ([commit c58d32c3](https://github.com/python/peps/commit/c58d32c33bd06eb386d3f33963a1434510528f68)) | Sponsor header on 41%<!-- n:sponsor_rule_split.after_sponsor_rule.sponsor_pct --> of new PEPs; debut share flat (37.2%<!-- n:sponsor_rule_split.before_sponsor_rule.debut_peps_pct --> → 39.1%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_peps_pct -->); 63.5%<!-- n:sponsor_rule_split.after_sponsor_rule.debut_sponsor_pct --> of debut PEPs name a sponsor ([§2.4 (b)](#24-change-over-time-at-the-process-change-points)) | Adopted, and no visible cost to newcomers among PEPs that reached the repository; effect on ideas that never did is unmeasurable |
| One canonical public thread on Discourse ([§1.5](#15-where-discussion-happens-and-who-takes-part)) | Discourse links 92.1%<!-- n:venue_split.discourse_official.discourse_pct --> after the switch, but already 46.9%<!-- n:venue_by_year.2019.discourse_pct --> in 2019; `Discussions-To` on 88.8%<!-- n:venue_split.discourse_official.discussions_to_pct --> ([§2.4 (c)](#24-change-over-time-at-the-process-change-points)) | The rule formalised a shift already under way; compliance high, not complete |
| (Not a stated goal) fewer rejections, faster decisions | "No" share 37.1%<!-- n:era_decisions.bdfl.no_pct --> → 29.2%<!-- n:era_decisions.steering_council.no_pct -->; acceptance median 116<!-- n:era_decisions.bdfl.time_Accepted_Final_median_days --> → 170<!-- n:era_decisions.steering_council.time_Accepted_Final_median_days --> days ([§2.4 (a)](#24-change-over-time-at-the-process-change-points)) | Too confounded to attribute ([§2.7](#27-numbers-we-trust-least-and-why), items 1 and 2) |

The honest reading is that the governance change replaced the *top* of the hierarchy, one
person by an elected council, but the data do not show it spreading per-PEP decisions more
widely: the delegate share was already at the same level before 2018. Whether the change made
the process faster or more permissive cannot be read from this data either. Early recording of
withdrawals as rejections explains little of the council-era drop in rejections
([§2.7](#27-numbers-we-trust-least-and-why), item 4), the acceptance slow-down may
reflect changes in record-keeping ([§2.7](#27-numbers-we-trust-least-and-why), item 1), and the newest cohorts are not finished. The three changes also
fall close together, between 2018 and 2022, next to the growth of typing and packaging
work under their own bodies ([§1.4](#14-who-decides-and-where-that-authority-comes-from)), so
none of them can be isolated.

### 4.5 Threats to validity

- **Construct: a status commit is a record, not a decision.** All timing uses the commit that
  changed `Status`. It matches the announced decision closely where both exist, but old records
  were sometimes updated years later ([§2.7](#27-numbers-we-trust-least-and-why), item 1;
  PEP 245 in [§2.6](#26-hand-spot-checks)).
- **Who decided is mostly unrecorded.** Only the delegate header names a decider. A PEP without
  one may have been decided by the BDFL, the council, or a delegate nobody recorded, so the
  delegated share is a lower bound and SC-versus-BDFL power cannot be measured per PEP.
- **Survivorship.** Ideas that never found a sponsor or were refused by editors leave no trace in
  the repository. Openness (§4.2) is measured only on proposals that passed those gates.
- **Right-censoring.** Recent cohorts are still open, and failures take longer, so their "no"
  rates are biased low ([§2.7](#27-numbers-we-trust-least-and-why), item 2).
- **Changing definitions.** The delegate header exists only since 2012, Withdrawn was used from
  2005 but listed in PEP 1 only in 2007, Provisional exists since 2018, and the venue headers
  became links only in 2022 ([§2.7](#27-numbers-we-trust-least-and-why), items 4, 5 and 10;
  [`docs/process-changes.md`](process-changes.md), rows 4, 8, 11, 19b). Comparing eras without
  accounting for these dates produces artefacts, as the delegate share shows.
- **Window effects and proxies.** Concentration measures depend on period length, and the
  sponsor share is only a proxy for outside authorship because core-developer membership is not
  in the data ([§2.7](#27-numbers-we-trust-least-and-why), items 6 and 7).
- **One trace.** Part 3 follows one accepted PEP. It illustrates role overlap and the
  release-cadence gap; it does not show how common they are.
- **Confounding.** The 2018–2022 changes overlap with each other and with domain-specific
  councils (§4.4); no comparison here is a controlled experiment.

### 4.6 Summary

Python's PEP process is formally open and formally hierarchical. Anyone may write a PEP, and
the data show a steady inflow of first-time authors even after a sponsor became mandatory. The
right to decide, however, flows down from a core team that elects its own council and is
exercised by a small set of delegates. The 2018 crisis replaced one person at the top with an elected
council, but delegation to individual deciders had started under the BDFL in 2012, and the data
show no further spread of decisions after the change. The main bottleneck is
not saying yes but saying no: rejections, withdrawals and deferrals take years, and the backlog
of stalled drafts persists across both governance models.
