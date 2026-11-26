# Projects (detailed)

> All real projects are nested under their employer in `master/experience.md` as `Project:`
> sub-headings — this file is a quick-reference index with stack + tag per project. Tags
> (`[Frontend]`, `[Backend]`, `[Full-Stack]`) follow the same convention as `experience.md` and
> `skills.md`: use them to decide whether a project belongs in a Frontend, Backend, or
> Full-Stack targeted resume.

## Microsoft.com Website (Surface Laptop & AEM/WCAG Accessibility)

**Employer:** Lumovy Technology Solutions (Client: Microsoft) — Mar 2024–Present
**Stack:** React/Next.js, TypeScript, LIT Framework, Storybook, AEM, Playwright, Jest
**Tag:** `[Frontend]`

WCAG-accessible, AEM-integrated web components for Microsoft.com content pages (Surface Laptop,
Defender for Cloud), with AEM dialog authoring (15+ custom fields/component) and Template Editor
policies across 10+ page types, SSR/SEO optimization, XSS-hardening across 20+ frontend
components (including a stored XSS fix in shared AEM HTL templates), axe-core WCAG 2.1 A/AA
accessibility audits, automated localization-folder provisioning across 22 locales, and
Playwright-based automated regression testing.

## Cascade Content Studio (CCS) — AI-Powered Content Generation

**Employer:** Lumovy Technology Solutions (Client: Microsoft) — Mar 2024–Present
**Stack:** C#, .NET, ASP.NET Core, SQL, Azure OpenAI (GPT models)
**Tag:** `[Backend]`

Internal tool for AI-powered content generation and automated content evaluation: 100+ secure
REST APIs/backend services, business logic, SQL data access, authentication/authorization,
prompt engineering, grounding-context preparation, and structured processing of model responses
into content, quality scores, and recommendations — supporting a platform handling 10M–100M
requests/month at 99.99% uptime, with prompt optimization to reduce token usage while keeping
results consistent. Hardened via S360 OSS/npm dependency-vulnerability remediation and
GitHub Copilot Component Governance agents; instrumented with Azure App Insights per-step
telemetry; enforced AI edit-instruction precedence/character-limit validation across AEM
dialogs; covered by a Playwright E2E suite (Page Object Model, mocked auth) and an AI-assisted
unit-test-generation agent.

## Community Facilities Planning Calculator (CFPC)

**Employer:** Graffitecs Solutions — 2023–2024
**Stack:** React/Next.js, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

Full-stack SaaS tool, led as team lead for 6 frontend engineers (collaborating with the business
team on requirements and coordinating with backend/UI-UX teams), implementing statistical
formulas for planning/allocating community facilities across 15+ demographic variables, with
50+ integrated REST API endpoints aggregating datasets (cutting calculations to under 2
seconds/request) and an intuitive data input/visualization UI — migrating the workflow from
manual Excel spreadsheets to the cloud and increasing planning/calculation speed by 50%.

## Resleeve AI

**Employer:** Graffitecs Solutions — 2023–2024
**Stack:** React/Next.js, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

"AI Created Fashion To Assist Your Imagination" — full-stack AI fashion-design platform: 4 key
AI-driven features (original design generation, design variations, sketch-to-design
transformation, AI-driven image retouching) with a .NET (ASP.NET Core Web API) layer handling
1,000+ design requests.

## The Gate

**Employer:** Graffitecs Solutions — 2023–2024
**Stack:** Next.js, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

Automated organizational workflow system adopted by 50+ internal users across 10+ departments,
featuring a custom workflow builder that lets admins configure their own multi-step approval
workflows (20+ unique templates) without developer involvement, with .NET (ASP.NET Core Web
API) REST API endpoints managing workflow state/approvals and an organizational-chart feature
for visualizing hierarchies.

## Three60 (Three60.pm)

**Employer:** Graffitecs Solutions — 2023–2024
**Stack:** ReactJS, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

Centralized project-management platform adopted across 3 organizations, led end-to-end
(planning through delivery) with a 4-person team. Approximately 50 interactive, responsive
ReactJS components with 90%+ core-component test coverage using Jest/React Testing Library,
plus a .NET (ASP.NET Core Web API) layer for core application data flows. Replaced Excel
records with centralized task/bug tracking and 100% bug traceability; supported project/task
management, Kanban boards, deadlines, priorities, notifications, attachments, progress/timeline
dashboards, ticket-linked pull requests, record search/filtering/sorting/pagination, and
authentication with role-based permissions.

The user supplied these expanded frontend details on November 18, 2026; the approximately
50-component estimate supersedes the earlier 20+ count.

## BASF Battery Recycling Platform (with BMW)

**Employer:** ILI Digital — 2022–2023
**Stack:** ReactJS, Axios, React Bootstrap, SCSS, Formik, Yup, i18next, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

Joint BMW–BASF battery recycling project spanning BMW Dealer, BASF Logistics, and BMW OEM
roles, integrated via a .NET (ASP.NET Core Web API) layer; fully automated the recycling order
process (100% automation, cutting order-processing time by ~70%). Built 10+ ReactJS pages with
reusable dashboard/table components, covering dealer collection requests and scheduling,
logistics assignments and packaging orders, and OEM monitoring through completion. Frontend
work included authentication and role-aware access, cookie-based sessions, credential-enabled
requests, centralized unauthorized-session handling, layered Axios API services, i18next
localization, form validation with Formik/Yup, input-sanitization safeguards, and more than
100 React component unit test cases. The sanitization mechanism was not specified; Formik/Yup
alone must not be presented as XSS protection.

## mcyclo

**Employer:** ILI Digital — 2022–2023
**Stack:** ReactJS, Next.js, .NET / ASP.NET Core Web API (REST API layer)
**Tag:** `[Full-Stack]`

Eco-conscious Styrodur® take-back/recycling system built with sales partners BACHL and ISOVER,
supporting 50+ partner collection points across Germany, with a .NET (ASP.NET Core Web API)
layer processing 500+ take-back requests.

## Personal / open-source projects

- (None captured yet — add any personal or open-source projects here if you have them; they strengthen a resume alongside employer work.)

## Additional user-confirmed technology context

Confirmed October 27, 2026:

- Microsoft/Lumovy, including CCS: microservices, clean architecture, TDD, and DDD.
- Microsoft/Lumovy engagement: Docker; not attributed to a specific project or deployment workflow.
- Graffitecs projects: GraphQL, MongoDB, microservices, and clean architecture; not attributed
  to individual projects because the user did not specify which ones.
- ILI Digital: microservices and clean architecture; not attributed to individual projects.

No new metrics, insurance-domain work, named regulations, or additional employment dates
were confirmed.
