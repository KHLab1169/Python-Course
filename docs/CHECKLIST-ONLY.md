# Exercises that stay checklist-only

Most exercises have hidden tests. The ones below don't, on purpose: each needs something the grader
doesn't have, or has no single right answer. The learner ticks off a checklist instead.

The grader runs the learner's code in the page, in Pyodide, with Python's standard library. It has no
other packages, network, threads, other processes, browser or Docker.

Partly tested exercises (`"partial": true`) aren't listed: their logic is checked, and a checklist
covers the rest.

## Basic checks that stay small

These partly tested exercises only check that the program runs, or that a name exists. The result can't
be judged by a program:

| Exercise | Why |
| --- | --- |
| A2.4b, list vs set | a table of timings |
| A4.3b, Composition rewrite | the learner's own design |
| A9.1b, timeit habits | timings, and an explanation |
| A10B.Pb, Build the suite | the tests are the work, and they need Playwright |
| A7B.4b, The order model in Pydantic | Pydantic models, which run on the learner's computer |
| A8C.5b, The same check as a state machine | a Hypothesis state machine, which runs under real Hypothesis on the learner's computer |
| A12.5a, Twenty problems | the learner picks the problems |

## Track 1

Of 318 exercises, 251 are fully tested, 46 are partly tested and 21 are checklist-only.

### Testing

| Exercise | Why it has no tests |
| --- | --- |
| 16.3a, Lint it | a linter on the learner's own programs |

### Packaging your programs

| Exercise | Why it has no tests |
| --- | --- |
| 18.1a, Package greetings | packaging and `pip` on the learner's machine |
| 18.1b, A command | packaging and `pip` on the learner's machine |
| 18.2a, Build a wheel | packaging and `pip` on the learner's machine |
| 18.2b, Standalone program | PyInstaller on the learner's machine |

### Project 2: Painting a pretty picture

| Exercise | Why it has no tests |
| --- | --- |
| P2.1b, First plot | the result is a picture, made with Matplotlib |
| P2.3b, Polish | the result is a picture, made with Matplotlib |

### Project 3: XML for all occasions

| Exercise | Why it has no tests |
| --- | --- |
| P3.1a, Write website.xml | an XML file, not a program; P3.1b reads it |

### Project 5: A virtual tea party

| Exercise | Why it has no tests |
| --- | --- |
| P5.1b, Two clients | two terminals connected at the same time; the server itself is tested in P5.1a |

### Project 7: Your own bulletin board

| Exercise | Why it has no tests |
| --- | --- |
| P7.3a, Escape output | the tests are the work, and they need Flask |

### Project 8: File sharing with XML-RPC

| Exercise | Why it has no tests |
| --- | --- |
| P8.2b, Two peers | two running servers; the peer itself is tested in P8.2a |

### Project 9: File sharing with a GUI

| Exercise | Why it has no tests |
| --- | --- |
| P9.1a, Window layout | a Tkinter window |
| P9.1b, Wire a button | a Tkinter window |
| P9.2a, Fetch from the GUI | a Tkinter window |
| P9.2b, Refresh the list | a Tkinter window |
| P9.3a, Status line | a Tkinter window |
| P9.3b, Stay responsive | a Tkinter window |

### Project 10: Your own arcade game

| Exercise | Why it has no tests |
| --- | --- |
| P10.1a, Window and loop | a Pygame window |
| P10.1b, Moving square | a Pygame window |
| P10.2a, Falling objects | a Pygame window |
| P10.2b, Score | a Pygame window |

## Track 2

Of 282 exercises, 119 are fully tested, 48 are partly tested and 115 are checklist-only.

### Data structures and algorithms

| Exercise | Why it has no tests |
| --- | --- |
| A2.Pa, Spec | a written plan or answer |

### Modules, packaging and environments

| Exercise | Why it has no tests |
| --- | --- |
| A5.2a, Clean room | `venv`, `pip` and `uv` on the learner's machine |
| A5.2b, Try uv | `venv`, `pip` and `uv` on the learner's machine |
| A5.3b, Build a wheel | building a package |
| A5.4a, Repository | Git and GitHub |
| A5.4b, Release | Git and GitHub |
| A5.Pb, Document it | a written plan or answer |
| A5.Pc, Fresh install test | `venv`, `pip` and `uv` on the learner's machine |

### Idiomatic and advanced Python

| Exercise | Why it has no tests |
| --- | --- |
| A6.Pc, Demo | a demo of the learner's own package; its parts are tested in A6.Pa and A6.Pb |

### Typing and code quality

| Exercise | Why it has no tests |
| --- | --- |
| A7.3a, Configure | Ruff, mypy or pre-commit on the learner's own project |
| A7.3b, Pre-commit | Ruff, mypy or pre-commit on the learner's own project |
| A7.4b, README quickstart | a written plan or answer |
| A7.Pb, Lint clean | Ruff, mypy or pre-commit on the learner's own project |
| A7.Pc, Hooked up | Ruff, mypy or pre-commit on the learner's own project |

### Data validation and test data

| Exercise | Why it has no tests |
| --- | --- |
| A7B.Pc, Pydantic, pytest and a report | Pydantic, pytest and Hypothesis on the learner's computer |

### Testing

| Exercise | Why it has no tests |
| --- | --- |
| A8.1b, Parametrize | the tests are the work, and they need pytest |
| A8.2a, tmp_path | the tests are the work, and they need pytest |
| A8.2b, Shared fixtures | the tests are the work, and they need pytest |
| A8.3a, Mock HTTP | the tests are the work, and they need pytest |
| A8.3b, Fake clock | the tests are the work, and they need pytest |
| A8.4a, Coverage | needs coverage.py |
| A8.4b, Hypothesis | needs Hypothesis |
| A8.Pa, Suite | the tests are the work, and they need pytest |
| A8.Pb, Workflow | a CI workflow or its settings |
| A8.Pc, Gate | a CI workflow or its settings |

### pytest in depth

| Exercise | Why it has no tests |
| --- | --- |
| A8B.5a, Make the suite safe in parallel | runs a test suite in parallel, in random order or many times |
| A8B.6a, Three flaky tests | runs a test suite in parallel, in random order or many times |
| A8B.6b, Why reruns would hide them | a written plan or answer |
| A8B.Pa, Audit and plan | a written plan or answer |
| A8B.Pb, Restructure the suite | runs a test suite in parallel, in random order or many times |
| A8B.Pc, CI with tiers | a CI workflow or its settings |

### Property-based testing

| Exercise | Why it has no tests |
| --- | --- |
| A8C.Pc, Run it for real and report | real Hypothesis, pytest and a CI workflow on the learner's computer |

### Concurrency and performance

| Exercise | Why it has no tests |
| --- | --- |
| A9.1a, Profile it | timings on the learner's machine |
| A9.2a, Thread pool | needs threads or processes |
| A9.2b, Race condition | needs threads or processes |
| A9.3b, Why not threads? | timings on the learner's machine |
| A9.5a, Decision table | a written plan or answer |
| A9.5b, Test the rubric | compares timings with the decision table |
| A9.Pa, Three versions | needs threads or processes |
| A9.Pb, Benchmark | timings on the learner's machine |
| A9.Pc, Write-up | a written plan or answer |

### asyncio in depth

| Exercise | Why it has no tests |
| --- | --- |
| A9B.Pc, Make it real and polite | a real HTTP client and a site to crawl |

### Web, APIs and databases

| Exercise | Why it has no tests |
| --- | --- |
| A10.3a, Todo CRUD | FastAPI and Pydantic |
| A10.3b, Validation and docs | FastAPI and Pydantic |
| A10.4a, ORM models | SQLAlchemy |
| A10.4b, Migration | SQLAlchemy and Alembic |
| A10.5a, Config | Pydantic settings |
| A10.5b, Container | Docker |
| A10.Pa, Auth | FastAPI and Pydantic |
| A10.Pb, Features | FastAPI and Pydantic |
| A10.Pc, Quality | a test database and a Docker image |

### Flask in depth

| Exercise | Why it has no tests |
| --- | --- |
| A10A.1a, A contact form that keeps its input | its templates are `.html` files, which the page can't load |
| A10A.3a, Pinned notes, with a schema change | SQLAlchemy and Flask-Migrate |
| A10A.4a, Register, delete, and log out safely | Flask extensions for logins and forms |
| A10A.5a, A test suite for the notes app | a test suite, run with pytest and coverage |
| A10A.Pa, Plan the app | a written plan or answer |
| A10A.Pb, Build the app | Flask extensions for logins and forms |
| A10A.Pc, Tests and CI | a CI workflow or its settings |
| A10A.Pd, Run it with gunicorn in Docker | Docker |

### Browser testing with Playwright

| Exercise | Why it has no tests |
| --- | --- |
| A10B.1a, Check the page structure | Playwright and a browser |
| A10B.1b, Record, then clean up | Playwright and a browser |
| A10B.2a, Sign the guestbook | Playwright and a browser |
| A10B.2b, Fix a flaky test | Playwright and a browser |
| A10B.3b, One table for every bad entry | Playwright and a browser |
| A10B.4a, Test the JSON API | Playwright and a browser |
| A10B.4b, Seed through the API, check in the browser | Playwright and a browser |
| A10B.5a, Read a failure from its trace | Playwright and a browser |
| A10B.5b, Run the suite in GitHub Actions | a CI workflow or its settings |
| A10B.Pa, Risk map and test plan | a written plan or answer |
| A10B.Pc, CI and handover | a CI workflow or its settings |

### Browser testing with Selenium

| Exercise | Why it has no tests |
| --- | --- |
| A10C.1a, Check the page structure | Selenium and a browser |
| A10C.2a, Sign the guestbook with explicit waits | Selenium and a browser |
| A10C.2b, Fix a flaky Selenium test | Selenium and a browser |
| A10C.3a, Write the page object | Selenium and a browser |
| A10C.3b, Screenshots on failure | Selenium and a browser |
| A10C.4a, Port three Playwright tests | Selenium and a browser |
| A10C.Pa, Plan the layers | a written plan or answer |
| A10C.Pb, Build the suite | Selenium and a browser |
| A10C.Pc, CI and artifacts | a CI workflow or its settings |

### Data with NumPy and pandas

| Exercise | Why it has no tests |
| --- | --- |
| A11.1a, Vectorise | NumPy |
| A11.1b, Broadcasting | NumPy |
| A11.2a, Clean | pandas |
| A11.2b, Aggregate | pandas |
| A11.3a, Five charts | Matplotlib |
| A11.3b, Notebook report | a notebook |
| A11.Pa, Pick | the learner chooses a dataset |
| A11.Pb, Analyse | pandas |
| A11.Pc, Share | a notebook |

### Capstone and career

| Exercise | Why it has no tests |
| --- | --- |
| A12.1a, Track | planning the learner's own capstone |
| A12.1b, One-page spec | planning the learner's own capstone |
| A12.2a, Skeleton | the learner's own capstone |
| A12.2b, CI from day one | a CI workflow or its settings |
| A12.3a, Features | the learner's own capstone |
| A12.3b, Tests and types | the learner's own capstone |
| A12.3c, Demo | the learner's own capstone |
| A12.4a, Docs | the learner's own capstone |
| A12.4b, Release | the learner's own capstone |
| A12.5b, Project walkthrough | the learner's own capstone |
| A12.5c, Review swap | the learner's own capstone |

### Career toolkit: Git, portfolio and QA interviews

| Exercise | Why it has no tests |
| --- | --- |
| A13.1b, Put one project on GitHub properly | work on GitHub |
| A13.2b, Write your GitHub profile README | portfolio or interview writing |
| A13.3b, Answer six classic test-design questions | portfolio or interview writing |
| A13.4b, Diagnose five flaky tests | portfolio or interview writing |
| A13.5a, A one-page test strategy | portfolio or interview writing |
| A13.5b, Three STAR stories | portfolio or interview writing |

### The wider ecosystem: roadmap extras

| Exercise | Why it has no tests |
| --- | --- |
| A14.4b, Set up one project three ways | compares tools on the learner's machine |
| A14.6b, Pick a framework for three projects | a written choice |

### Software engineering practice

| Exercise | Why it has no tests |
| --- | --- |
| A15.4b, Containerise a small service | Docker |
| A15.5b, Review a pull request | a written code review |

### Security tooling

| Exercise | Why it has no tests |
| --- | --- |
| A15B.4a, A security workflow | a CI workflow or its settings |
| A15B.Pa, Triage the findings | a written plan or answer |
| A15B.Pc, Make it stick | a CI workflow or its settings |

### Kubernetes for Python developers

| Exercise | Why it has no tests |
| --- | --- |
| A15C.1a, Deploy the greeter | a Kubernetes cluster |
| A15C.Pa, Plan the deployment | a written plan or answer |
| A15C.Pb, Write the manifests | Kubernetes manifests in YAML, deployed to a cluster |

## Track 3

Of 58 exercises, 0 are fully tested, 36 are partly tested and 22 are checklist-only.

### LLM evaluation harness

| Exercise | Why it has no tests |
| --- | --- |
| I1.1a, Golden dataset | Pydantic |
| I1.2b, LLM as judge | Pydantic |
| I1.2c, Run the suite | built on the learner's own dataset, bot and scorers |
| I1.4a, End-to-end demo | scikit-learn |
| I1.4b, README and CV bullets | a README and CV bullets |

### AI bug triage assistant

| Exercise | Why it has no tests |
| --- | --- |
| I2.2a, Embed and index | NumPy and scikit-learn |
| I2.3a, Baseline classifier | scikit-learn |
| I2.3b, Structured drafts | Pydantic |
| I2.3c, Compare | compares a live model with the classifier, and a write-up |
| I2.4a, Service | FastAPI |
| I2.4b, README and CV bullets | a README and CV bullets |

### Test-writing agent

| Exercise | Why it has no tests |
| --- | --- |
| I3.1b, Sandboxed runner | runs pytest in another process |
| I3.2c, Scripted run | runs pytest in another process |
| I3.4a, Benchmark | runs pytest in another process |
| I3.4b, README and CV bullets | a README and CV bullets |

### Log-based intrusion detector

| Exercise | Why it has no tests |
| --- | --- |
| S1.1a, Detection list | a written plan or answer |
| S1.4a, Tests and CI | the learner's own tests and CI |
| S1.4b, README and CV bullets | a README and CV bullets |

### File integrity monitor

| Exercise | Why it has no tests |
| --- | --- |
| S2.4a, Tests and CI | the learner's own tests and CI |
| S2.4b, README and CV bullets | a README and CV bullets |

### Secrets and dependency auditor

| Exercise | Why it has no tests |
| --- | --- |
| S3.4a, Pre-commit hook | a pre-commit hook and a CI workflow in YAML |
| S3.4b, README and CV bullets | a README and CV bullets |
