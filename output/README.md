# output/

Final exported resumes go here, e.g. `output/acme-corp-resume.pdf`.

Generated from the Word template in [templates/word-template-guidelines.md](../templates/word-template-guidelines.md),
using the final content from `jobs/<company>/targeted-resume.md`.

## General frontend resume

[Editable source](frontend/resume.md) and
[PDF](frontend/Muhammad_Adeel_Senior_Frontend_Engineer.pdf) follow the reference
resume's serif typography, ruled sections, right-aligned dates, and project-based
experience. Only achievement numbers labeled **Verified** in
`master/achievements.md` are included; unmeasured "Added" metrics are omitted.

Rebuild from the repository root:

```powershell
python scripts\build_frontend_resume_pdf.py
```

The frontend builder reuses the shared renderer with an opt-in reference layout;
existing company-specific builders retain their original styles.

## Frontend role with Arabic/RTL

[Tailored editable resume](../jobs/frontend-rtl/targeted-resume.md) and
[PDF](frontend-rtl/Muhammad_Adeel_Frontend_Engineer_RTL.pdf) emphasize responsive
components, accessibility, Arabic/right-to-left internationalization, performance,
testing, and design/backend collaboration. User-confirmed Graffitecs RTL experience
and the rebuild command are recorded in the
[application notes](../jobs/frontend-rtl/tailoring-notes.md).

## Frontend role with TypeScript and Angular

[Tailored editable resume](../jobs/frontend-angular/targeted-resume.md) and
[PDF](frontend-angular/Muhammad_Adeel_Frontend_Engineer_Angular.pdf) emphasize
TypeScript, Angular/RxJS, reusable components, REST integration, OAuth/JWT,
middleware, state management, and testing. Confirmed experience, remaining gaps,
and the rebuild command are recorded in the
[application notes](../jobs/frontend-angular/tailoring-notes.md).

## Frontend React Developer

[Tailored editable resume](../jobs/frontend-react/targeted-resume.md) and
[PDF](frontend-react/Muhammad_Adeel_Frontend_React_Developer.pdf) emphasize React,
Redux, React Router, reusable components, unit testing, and backend API integration.
Confirmed routing experience and the rebuild command are recorded in the
[application notes](../jobs/frontend-react/tailoring-notes.md).

## React role with banking and platform support

[Tailored editable resume](../jobs/frontend-react-banking/targeted-resume.md) and
[PDF](frontend-react-banking/Muhammad_Adeel_React_Developer_Banking.pdf) emphasize
React components, performance, testing, security, PostgreSQL queries/migrations,
and confirmed Graffitecs banking and platform/hosting support experience.
Scope limits and the rebuild command are recorded in the
[application notes](../jobs/frontend-react-banking/tailoring-notes.md).
