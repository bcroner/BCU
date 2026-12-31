# Course catalog, version 0.1

Made by `python3 tools/catalog.py --write` from [`data/courses.json`](../data/courses.json). Edit the data, not this page.

Every course is 3 credits. The label says how sure anyone is of what it teaches:

| Label | Meaning |
|---|---|
| established | Tested and in wide use |
| research | BCU's own work, not yet confirmed |
| contested | Honest people disagree: both sides taught from their own texts |
| practice | Shown by doing it |

## COR: Shared core

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **COR101** Writing plainly | 1 | practice | none | Write one page a stranger understands on first reading |
| **COR102** Numbers in daily life | 1 | established | none | Estimate, read a chart, and catch a misleading percentage |
| **COR103** Working with AI | 1 | practice | none | Direct an AI, check its work, and say which parts are yours |
| **COR104** How we know: evidence and measurement | 2 | established | COR102 | Measure something three ways and state how wrong you could be |
| **COR105** Logic and argument | 2 | established | none | Find the hidden premise and the broken step in a real argument |
| **COR106** Money, contracts and taxes | 2 | practice | COR102 | Keep a budget, file a simple return, read a contract before signing |
| **COR107** Speaking and debate | 3 | practice | COR105 | Argue either side of a question fairly, then the other |
| **COR108** Civilization from its own documents, to 1500 | 3 | contested | COR101 | Read an original source and say what it does and does not prove |
| **COR109** The American founding and Constitution | 4 | contested | COR105 | Explain each article and amendment and a live dispute about it |
| **COR110** Body, sleep, food and first aid | 5 | established | none | Pass a first-aid and CPR course and run your own training plan |
| **COR111** Make and repair | 6 | practice | none | Build one useful object and repair one broken one |
| **COR112** Leading and serving | 7 | practice | COR107 | Run a crew project from plan to clean-up and account for the money |

**Texts read in the original (or a full translation)**

- COR108: Thucydides, History of the Peloponnesian War; Plutarch, Life of Lycurgus; Augustine, City of God (selections)
- COR109: The Federalist, nos. 10, 51, 78; Brutus, nos. 1 and 11; Frederick Douglass, What to the Slave Is the Fourth of July?

## NPH: New Physics

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **NPH101** Premises: atoms as stars | 1 | research | none | State each premise in one sentence, and what would show it false |
| **NPH102** Measuring the physical world | 2 | established | COR102 | Time, weigh and measure with stated uncertainty |
| **NPH103** Motion and force | 3 | established | NPH102 | Predict where a thrown, dropped or sliding body ends up, then check |
| **NPH104** Mass and age: the two properties | 3 | research | NPH101 | Place a body on the age ladder and say what the model then expects |
| **NPH105** Energy, heat and waves | 4 | established | NPH103 | Do an energy account of a house, an engine and a string |
| **NPH106** Stars as measured | 4 | established | NPH103 | Read a star's temperature, brightness and mass from public data |
| **NPH107** Fuel, core and burn rate | 5 | research | NPH104, NPH106 | Work through the fuel-and-core picture for several bodies |
| **NPH108** Electricity, magnetism and light | 5 | established | NPH105, NMA105 | Build and measure a motor, a radio and a lens |
| **NPH109** The old account of atoms, as the rival | 6 | established | NPH108, NMA108 | Use the account behind today's chips, medicine and power plants, and say where the new model differs |
| **NPH110** Registering a prediction | 6 | research | NPH104, COR104 | Write down the rule, the test and the pass mark before seeing data |
| **NPH111** Bodies in bond | 7 | research | NPH107, NPH109 | Predict a bond by the new model and by its rival, side by side |
| **NPH112** Laboratory: precision measurement | 7 | established | NPH108 | Repeat a published measurement within its stated error |
| **NPH113** Scale: very small people, very large people | 8 | research | NPH107 | Carry one quantity across scales and list where the comparison breaks |
| **NPH114** Failures and lessons | 9 | research | NPH110 | Write an honest entry for a prediction that failed, and what it taught |
| **NPH115** Senior test, part 1 | 8 | research | NPH110, NPH112 | Register one new prediction that the two accounts disagree on |
| **NPH116** Senior test, part 2 | 9 | research | NPH115 | Run it, publish the result either way, and defend it |

## NCH: New Chemistry

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **NCH101** Premises of chronistry | 1 | research | none | State the mass-and-age premises and what would show each one false |
| **NCH102** Measuring matter, and laboratory safety | 2 | established | COR102 | Weigh, mix and separate cleanly, plan for a spill, and refuse an unsafe job |
| **NCH103** Reactions you can see | 3 | established | NCH102 | Balance a reaction and predict the mass that comes out |
| **NCH104** Bonds as shared mass | 3 | research | NCH101 | Describe a bond in the model's terms and draw it from outside |
| **NCH105** The age ladder and reactivity | 4 | research | NCH104 | Rank a set of partners by the model before looking them up |
| **NCH106** Materials: metals, glass, plastic, ceramic | 4 | established | NCH103 | Choose a material for a job and defend the choice with data |
| **NCH107** Heat and rate of reaction | 5 | established | NCH103, NMA105 | Measure a rate and predict it at another temperature |
| **NCH108** Building a chemical language | 5 | research | NCH105, COR105, NMA101 | Write a rule set with no equals sign that a machine can run |
| **NCH109** Carbon chemistry and living things | 6 | established | NCH107 | Name, draw and predict simple carbon compounds |
| **NCH110** Analysis: what is in this sample? | 6 | established | NCH109 | Identify an unknown by two independent methods |
| **NCH111** Computational chronistry | 7 | research | NCH108 | Run the BDECAD engine and compare its miss with a simple baseline |
| **NCH112** The old account of bonds, as the rival | 7 | established | NCH109, NCH110 | Use the account today's industry runs on, and say where the new model differs |
| **NCH113** Food and flavor chemistry | 8 | established | NCH109 | Design, cook and blind-test a recipe from a flavor prediction |
| **NCH114** Protein shape as a search problem | 9 | research | NCH111 | Set up a small folding case and score it against a measured shape |
| **NCH115** Senior test, part 1 | 8 | research | NCH111, NCH112 | Register one prediction on compounds nobody in the class has looked up |
| **NCH116** Senior test, part 2 | 9 | research | NCH115 | Run it, publish the result either way, and defend it |

## NMA: New Mathematics

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **NMA101** Everything from NAND | 1 | established | none | Build NOT, AND, OR and an adder from one operation, on paper and on a breadboard |
| **NMA102** Fractions never reduced, and two zeros | 2 | research | NMA101 | Compute in one's complement, and tell the same word from the same value |
| **NMA103** Algebra and functions | 3 | established | none | Model a real quantity and say where the model stops working |
| **NMA104** Infinity and infinitesimals as numbers | 3 | research | NMA102 | Add, multiply and divide with H and e, and carry a problem through 1/0 |
| **NMA105** Calculus 1 | 4 | established | NMA103 | Find rates and best values, and check by computer |
| **NMA106** Proof | 4 | established | NMA101, NMA103 | Write a proof a classmate can check line by line and a machine will accept |
| **NMA107** Complex words and the shift machine | 5 | research | NMA104 | Run a program of shifts by hand and predict every success and FAIL |
| **NMA108** Calculus 2 | 5 | established | NMA105 | Add up changing quantities in one and several dimensions |
| **NMA109** Logic, satisfiability (3SAT) and cost | 6 | established | NMA101, COR105 | Turn a puzzle into clauses, solve it, and measure how the work grows |
| **NMA110** Linear algebra | 6 | established | NMA106 | Solve large systems, and count the multiplications in a matrix product |
| **NMA111** The theorem machine | 7 | research | NMA109 | Turn a statement into NAND cells and prove it by showing its opposite is impossible |
| **NMA112** Probability and statistics | 7 | established | NMA108 | Say how surprising a result is, honestly |
| **NMA113** Laws kept and laws broken | 8 | research | NMA106, NMA107 | Say which familiar laws the new numbers keep, with a proof or a counterexample |
| **NMA114** Open claims | 9 | research | NMA109, NMA110 | Test a claimed fast 3SAT method and an integer neural network, and say what a proof still needs |
| **NMA115** Senior test, part 1 | 8 | research | NMA111 | Choose an open question in the new mathematics and state what would settle it |
| **NMA116** Senior test, part 2 | 9 | research | NMA115 | Publish a proof, a counterexample, or an honest partial result |

## AIE: AI-Assisted Engineering

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **AIE101** Drawing and making | 1 | practice | none | Go from sketch to CAD to a part that fits |
| **AIE102** Programming with an AI partner | 2 | practice | COR103 | Ship a small tested program and explain every line |
| **AIE103** Statics and strength | 3 | established | AIE101, NMA103 | Size a beam and break one to check |
| **AIE104** Circuits and power | 3 | established | NMA103 | Build a power supply that is safe to touch |
| **AIE105** Materials and manufacturing | 4 | established | AIE103 | Pick a process and price a part at 1, 100 and 10,000 |
| **AIE106** Embedded systems and sensors | 4 | established | AIE102, AIE104 | Make a device that senses, decides and fails safe |
| **AIE107** Checking what the machine made | 5 | practice | AIE102, AIE103 | Find the planted errors in ten AI-made designs |
| **AIE108** Heat and fluids | 5 | established | AIE103, NMA105 | Cool a computer and size a pump |
| **AIE109** Robotics | 6 | established | AIE106 | Make an arm pick and place, with an independent stop |
| **AIE110** Verified design | 6 | established | AIE107, NMA109 | Write the rules a design must meet and prove it meets them |
| **AIE111** Chips from the open instruction set up | 7 | established | AIE104, AIE106 | Put a small RISC-V core on a test board |
| **AIE112** Safety, codes and liability | 7 | established | AIE103 | Find the codes that govern a product and who signs for it |
| **AIE113** Reliability and testing | 8 | established | AIE105, NMA112 | Plan a test that could embarrass you, then run it |
| **AIE114** Cost and supply | 9 | practice | AIE105 | Take 30% out of a product's cost without hiding it from the buyer |
| **AIE115** Senior build, part 1 | 8 | practice | AIE109, AIE112 | Design something a named customer has asked for |
| **AIE116** Senior build, part 2 | 9 | practice | AIE115 | Deliver it, tested, with its failures written down |

## ENT: Entrepreneurship

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **ENT101** Find a problem people pay to solve | 1 | practice | none | Hold ten customer conversations without pitching |
| **ENT102** First sale | 2 | practice | ENT101 | Take money from a stranger for something you delivered |
| **ENT103** Books and cash | 3 | practice | ENT102, COR106 | Keep books an accountant accepts and forecast 13 weeks of cash |
| **ENT104** Pricing and margin | 3 | practice | ENT102 | Raise a price and measure what happened |
| **ENT105** Selling | 4 | practice | ENT102 | Run a weekly pipeline and lose politely |
| **ENT106** Business law and licenses | 4 | established | ENT103 | Register, insure and license your own business correctly |
| **ENT107** Operations | 5 | practice | ENT103 | Write the procedure so somebody else can do the job |
| **ENT108** Marketing that tells the truth | 5 | practice | ENT105 | Buy or earn 100 leads and know what each one cost |
| **ENT109** Hiring and paying people | 6 | practice | ENT106, ENT107 | Make one lawful hire or contract and run one payroll |
| **ENT110** AI and robots in a small firm | 6 | practice | ENT107, COR103 | Automate one task and prove it saved money |
| **ENT111** Funding without losing the firm | 7 | established | ENT103, ENT106 | Compare a loan, a partner and an investor in dollars and control |
| **ENT112** Taxes for owners | 7 | established | ENT106 | Set aside the right money and file on time |
| **ENT113** Risk, insurance and disputes | 8 | established | ENT106 | List what could close you, and insure or remove it |
| **ENT114** Buying a business | 9 | established | ENT111 | Value a small firm from its books and find what it hides |
| **ENT115** Your business, part 1 | 8 | practice | ENT109, ENT112 | Show six straight months of profit with checked books |
| **ENT116** Your business, part 2 | 9 | practice | ENT115 | Reach the graduation gate in ENTREPRENEURSHIP.md |

## POL: Politics

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **POL101** What government is for | 1 | contested | none | State three rival answers so well their authors would agree |
| **POL102** How a bill, a budget and an agency really work | 2 | established | POL101 | Trace one real dollar and one real rule from start to finish |
| **POL103** Constitutions compared | 3 | established | POL101 | Compare how four countries stop the powerful |
| **POL104** Individual and state | 3 | contested | POL101 | Argue liberty against order from both sides |
| **POL105** Elections and their rules | 4 | established | POL102 | Recount a precinct and compare five voting methods |
| **POL106** Conservatism from its own authors | 4 | contested | POL101 | State the best case and the best objection |
| **POL107** Socialism and its critics | 5 | contested | POL101 | State the best case and the best objection |
| **POL108** Direct democracy | 5 | contested | POL105 | Run a real one-person-one-vote decision and review how it went |
| **POL109** Equal protection of the law | 6 | contested | POL103, COR109 | Brief both sides of the major cases, from Dred Scott to today |
| **POL110** War, peace and diplomacy | 6 | contested | POL103 | Write the case for and against one real war |
| **POL111** Local government | 7 | practice | POL102 | Attend, record and speak at a real public meeting |
| **POL112** Numbers in politics | 7 | established | POL105, COR104 | Find what a poll or study can and cannot show |
| **POL113** Free speech | 8 | contested | POL104 | Defend the speech you like least, and state the strongest limit |
| **POL114** Propaganda and persuasion | 9 | established | POL112 | Take apart a campaign from your own side |
| **POL115** Senior policy, part 1 | 8 | practice | POL111, POL112 | Write a real proposal, with its cost and its best opponent's case |
| **POL116** Senior policy, part 2 | 9 | practice | POL115 | Put it before the body that could adopt it |

**Texts read in the original (or a full translation)**

- POL101: Hobbes, Leviathan (selections); Locke, Second Treatise; Rousseau, The Social Contract
- POL104: Mill, On Liberty; Stephen, Liberty, Equality, Fraternity
- POL106: Burke, Reflections on the Revolution in France; Paine, Rights of Man; Kirk, The Conservative Mind
- POL107: Marx and Engels, The Communist Manifesto; Hayek, The Road to Serfdom; Orwell, Homage to Catalonia
- POL108: Madison, Federalist no. 10; Rousseau, The Social Contract, book 3; Lippmann, Public Opinion
- POL109: Plessy v. Ferguson, majority and Harlan dissent; Brown v. Board of Education; SFFA v. Harvard, majority and dissents
- POL110: Thucydides, the Melian Dialogue; Kant, Perpetual Peace; Clausewitz, On War (selections)
- POL113: Milton, Areopagitica; Mill, On Liberty, chapter 2; Marcuse, Repressive Tolerance

## ECO: Economics

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **ECO101** Prices, trade and work | 1 | established | COR102 | Explain a real price change with supply, demand and rules |
| **ECO102** Accounting for a household, a firm and a country | 2 | established | ECO101, COR106 | Read all three sets of books |
| **ECO103** Money and banking | 3 | contested | ECO102 | Explain how money is made today and argue for one alternative |
| **ECO104** Gold, paper and digital money | 3 | contested | ECO103 | Compare what each did to prices and to savers |
| **ECO105** Data and cause | 4 | established | ECO101, COR104 | Tell a cause from a coincidence in real data |
| **ECO106** Markets and their limits | 4 | contested | ECO101 | State the best case for and against leaving it to the market |
| **ECO107** Capital and labor | 5 | contested | ECO106 | Argue who earns what, and why |
| **ECO108** Planning and knowledge | 5 | contested | ECO106 | Explain the calculation debate and test it on one industry |
| **ECO109** Taxes and public spending | 6 | established | ECO102 | Work out who really pays one tax |
| **ECO110** Booms, busts and what to do | 6 | contested | ECO103 | Defend two rival accounts of one real crisis |
| **ECO111** Housing, health and schooling | 7 | established | ECO105, ECO109 | Find why one of them costs what it does where you live |
| **ECO112** Trade between countries | 7 | contested | ECO106 | Argue for and against one real tariff |
| **ECO113** The firm | 8 | established | ECO101 | Explain why a job is done inside a company or bought outside |
| **ECO114** Automation and work | 9 | contested | ECO105, ECO113 | Forecast one job's next ten years and register the forecast |
| **ECO115** Senior study, part 1 | 8 | practice | ECO105, ECO113 | Register a question, a data source and a method |
| **ECO116** Senior study, part 2 | 9 | practice | ECO115 | Publish the study, its data and what would overturn it |

**Texts read in the original (or a full translation)**

- ECO103: Hume, Of Money; Menger, On the Origin of Money; Keynes, A Tract on Monetary Reform
- ECO104: Bryan, Cross of Gold speech; Friedman and Schwartz, A Monetary History of the United States (selections); Bernanke, Essays on the Great Depression (selections)
- ECO106: Smith, The Wealth of Nations (selections); Pigou, The Economics of Welfare (selections); Coase, The Problem of Social Cost
- ECO107: Marx, Capital, volume 1 (selections); Boehm-Bawerk, Karl Marx and the Close of His System
- ECO108: Lange, On the Economic Theory of Socialism; Hayek, The Use of Knowledge in Society
- ECO110: Keynes, The General Theory (selections); Hayek, Prices and Production; Friedman, The Role of Monetary Policy
- ECO112: Ricardo, Principles of Political Economy, chapter 7; Hamilton, Report on Manufactures
- ECO114: Ricardo, On Machinery; Keynes, Economic Possibilities for our Grandchildren; Simon, The Shape of Automation

## PHI: Philosophy

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **PHI101** What makes a life good? | 1 | contested | none | Defend two rival answers and live by one for a month |
| **PHI102** Formal logic | 2 | established | COR105 | Prove or refute an argument in symbols |
| **PHI103** What can we know? | 3 | contested | PHI101 | State the skeptic's case and answer it |
| **PHI104** Right and wrong | 3 | contested | PHI101 | Work one hard case under three systems |
| **PHI105** God, faith and doubt | 4 | contested | PHI103 | State the best case for and against, without mockery |
| **PHI106** Philosophy of science | 4 | contested | PHI103, COR104 | Say what separates a bold new theory from a bad one |
| **PHI107** Justice | 5 | contested | PHI104 | Divide a real budget and defend the division |
| **PHI108** Mind and machine | 5 | contested | PHI103 | Say what would convince you a machine thinks |
| **PHI109** Free will and responsibility | 6 | contested | PHI104 | Decide a case both ways |
| **PHI110** Beauty and craft | 6 | contested | PHI101 | Judge a work and give reasons that could change a mind |
| **PHI111** The individual and the group | 7 | contested | PHI104 | Say when a person may be judged as a member of a group, if ever |
| **PHI112** Ethics of AI and robots | 7 | contested | PHI108 | Write rules for one real robot and find how they fail |
| **PHI113** Traditions of the East | 8 | contested | PHI101 | Read each on its own terms and argue with it |
| **PHI114** Paradox and infinity | 9 | established | PHI102 | Explain four paradoxes and what each one cost |
| **PHI115** Senior argument, part 1 | 8 | practice | PHI106, PHI107 | Write the strongest case against your own view |
| **PHI116** Senior argument, part 2 | 9 | practice | PHI115 | Defend your view in public against a real opponent |

**Texts read in the original (or a full translation)**

- PHI101: Aristotle, Nicomachean Ethics (selections); Epicurus, Letter to Menoeceus; Epictetus, Enchiridion
- PHI103: Descartes, Meditations; Hume, Enquiry Concerning Human Understanding; Reid, Inquiry into the Human Mind (selections)
- PHI104: Kant, Groundwork; Mill, Utilitarianism; Nietzsche, On the Genealogy of Morality
- PHI105: Aquinas, Summa Theologiae (the Five Ways); Hume, Dialogues Concerning Natural Religion; Pascal, Pensees (selections)
- PHI106: Popper, Conjectures and Refutations (selections); Kuhn, The Structure of Scientific Revolutions; Lakatos, Falsification and the Methodology of Research Programmes
- PHI107: Plato, Republic (selections); Rawls, A Theory of Justice (selections); Nozick, Anarchy, State, and Utopia (selections)
- PHI108: Turing, Computing Machinery and Intelligence; Searle, Minds, Brains, and Programs; Dennett, Consciousness Explained (selections)
- PHI109: Hume, Of Liberty and Necessity; Kant, Critique of Practical Reason (selections)
- PHI110: Hume, Of the Standard of Taste; Tolstoy, What Is Art?
- PHI111: King, Letter from Birmingham Jail; Sowell, A Conflict of Visions; Taylor, The Politics of Recognition
- PHI112: Asimov, Runaround; Bostrom, Superintelligence (selections); Bryson, Robots Should Be Slaves
- PHI113: Confucius, Analects; Zhuangzi (inner chapters); The Dhammapada

## HIS: History

| Course | Term | Label | Needs (before or alongside) | By the end you can |
|---|---|---|---|---|
| **HIS101** How to read a source | 1 | established | none | Date it, place it, and say who it was meant to persuade |
| **HIS102** The ancient world | 2 | contested | HIS101 | Weigh two sources that disagree |
| **HIS103** Empires, east and west | 3 | established | HIS102 | Compare how four empires taxed, fought and fell |
| **HIS104** Faith and power, 300 to 1500 | 3 | contested | HIS102 | Tell one conflict from both sides' own writings |
| **HIS105** Science and machines, 1500 to 1900 | 4 | established | HIS103 | Rebuild one historic experiment or machine |
| **HIS106** Exploration and conquest | 4 | contested | HIS103 | Tell one conquest from both sides' own records |
| **HIS107** Slavery and abolition across the world | 5 | contested | HIS106 | Give the scale, the profit, the defenders and the enders, with sources |
| **HIS108** The United States to 1877 | 5 | contested | HIS101, COR109 | Argue the causes of the Civil War from 1861 documents |
| **HIS109** The United States since 1877 | 6 | contested | HIS108 | Tell one event as two honest opponents would |
| **HIS110** Two world wars | 6 | contested | HIS105 | Explain one decision with only what was known that day |
| **HIS111** Mass murder by governments | 7 | established | HIS110 | Document one case from archives, and answer a denier with evidence |
| **HIS112** Business and invention | 7 | established | HIS105 | Write the history of one firm from its own records |
| **HIS113** Numbers in history | 8 | established | HIS101, COR102 | Rebuild a population, price or wage series and state its error |
| **HIS114** Local and family history | 9 | practice | HIS101 | Archive something that would have been lost |
| **HIS115** Senior history, part 1 | 8 | practice | HIS109, HIS113 | Find a question with sources nobody has used well |
| **HIS116** Senior history, part 2 | 9 | practice | HIS115 | Publish it with every source open to checking |

**Texts read in the original (or a full translation)**

- HIS102: Herodotus, Histories (selections); Plutarch, On the Malice of Herodotus
- HIS104: Fulcher of Chartres, Chronicle (selections); Ibn al-Athir, Chronicle (selections)
- HIS106: Bernal Diaz, The Conquest of New Spain (selections); Leon-Portilla, The Broken Spears
- HIS107: Equiano, Interesting Narrative; Calhoun, Speech on the Reception of Abolition Petitions; Douglass, Narrative of the Life
- HIS108: Mississippi Declaration of Secession; Lincoln, First Inaugural; Stephens, Cornerstone Speech
- HIS109: Washington, Atlanta Exposition Address; Du Bois, The Souls of Black Folk (selections); Coolidge, Speech on the Inspiration of the Declaration
- HIS110: Keynes, The Economic Consequences of the Peace; Mantoux, The Carthaginian Peace
