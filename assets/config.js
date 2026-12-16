/* ==========================================================================
   D165 Special Education — site settings. Edit this file to update the site.
   Anything left as "" or an empty list is hidden instead of showing a blank.
   No rebuild is needed for anything in this file; it is read in the browser.
   ========================================================================== */
window.D165SPED = {

  // ---- The people families contact -------------------------------------
  director: {
    name: "Jennifer Haas",
    title: "Director of Special Education",
    phone: "815-568-7407",
    phoneHref: "tel:+18155687407",
    email: "jhaas@marengo165.org",
    photo: ""              // e.g. "assets/jennifer-haas.jpg" — blank shows no photo
  },

  interpreter: {
    name: "Paola Ruiz",
    title: "District interpreter",
    phone: "815-568-7632",
    phoneHref: "tel:+18155687632",
    // Shown in Spanish on the interpreting callout. Set to "" to hide.
    es: "¿Necesita un intérprete? Llame a Paola Ruiz al 815-568-7632."
  },

  preschool: {
    name: "Karen Weeks",
    title: "Director of Preschool",
    phone: "815-568-7632",
    phoneHref: "tel:+18155687632",
    email: "",             // add when confirmed; blank hides the email link
    building: "Locust Elementary School"
  },

  district: {
    name: "Marengo Union Elementary CSD #165",
    address: "816 E. Grant Hwy., Marengo, IL 60152",
    mapUrl: "https://www.marengo165.org/apps/maps/",
    phone: "(815) 568-8323",
    phoneHref: "tel:+18155688323",
    fax: "(815) 568-8367",
    staffDirectory: "https://www.marengo165.org/apps/staff/"
  },

  // ---- Site-wide notice. Set text to "" to hide the band. ---------------
  alert: { text: "", link: "", linkText: "" },

  // ---- Documents on the Resources & Forms page --------------------------
  // Each entry: title, note, and one or more links. Two links render as
  // "English" / "Español"; one renders as a single button with its label.
  documents: [
    {
      title: "Notice of Procedural Safeguards",
      note: "Your legal rights as the parent or guardian of a student with a disability (ISBE, PDF)",
      links: [
        { label: "English", url: "https://www.isbe.net/SPEDReqNotConForms/nc_proc_sfgrds_34-57j.pdf" },
        { label: "Español", url: "https://www.isbe.net/SPEDReqNotConForms/nc_proc_sfgrds_34-57j_sp.pdf", lang: "es" }
      ]
    },
    {
      title: "Procedures for Behavioral Interventions",
      note: "District policy on behavioral interventions for students with disabilities",
      links: [{ label: "Open", url: "https://aptg.co/Q5xSfx" }]
    },
    {
      title: "Understanding PUNS: A Guide to PUNS",
      note: "Illinois DHS guide to the Prioritization of Urgency of Need for Services database (PDF)",
      links: [
        { label: "English", url: "https://www.dhs.state.il.us/OneNetLibrary/27897/documents/Brochures/4313.pdf" },
        { label: "Español", url: "https://www.dhs.state.il.us/OneNetLibrary/27897/documents/Brochures/4313S.pdf", lang: "es" }
      ]
    },
    {
      title: "IL ABLE Brochure",
      note: "Tax-advantaged savings accounts for people with disabilities (PDF)",
      links: [
        { label: "English", url: "https://illinoisable.com/Docs/IL%20ABLE%20Brochure%20Public%20Education.pdf" },
        { label: "Español", url: "https://illinoisable.com/Docs/IL%20ABLE%20Brochure%20Public%20Education%20Esp.pdf", lang: "es" }
      ]
    }
  ],

  // ---- State & community resources on the Resources & Forms page --------
  resources: [
    { title: "Illinois State Board of Education", note: "State special education rules, guidance, and required notices", url: "https://www.isbe.net/specialeducation" },
    { title: "IDEA (federal law)", note: "The federal law governing services for children with disabilities", url: "https://www.ed.gov/laws-and-policy/individuals-disabilities/idea" },
    { title: "Illinois PUNS", note: "Database for people seeking Developmental Disability Waiver services", url: "https://www.dhs.state.il.us/page.aspx?item=41131" },
    { title: "Illinois ABLE", note: "Savings accounts that don't affect disability benefits eligibility", url: "https://illinoisable.com/" },
    { title: "Service, Inc. of Illinois", note: "Support across 22 Northern Illinois counties for intellectual and developmental disabilities", url: "https://www.svcincofil.org/" },
    { title: "Options & Advocacy", note: "McHenry County early intervention, in-home support, autism, and counseling", url: "https://www.optionsandadvocacy.org/" },
    { title: "NISRA", note: "Year-round recreation programs for people with disabilities", url: "https://www.nisra.org/" },
    { title: "GiGi's Playhouse McHenry", note: "Free programs for people with Down syndrome and their families", url: "https://gigisplayhouse.org/mchenry/" }
  ],

  // ---- Preschool screening window (Child Find page) ---------------------
  // Shown as a line on the Child Find page. Set text to "" to hide it.
  screening: {
    text: "Screenings are held monthly for District 165 and Riley District 18, in English and Spanish, for children from 2 years 10 months to 5 years old.",
    ages: "2 years 10 months to 5 years old"
  },

  // ---- Timelines quoted on the Child Find page (school days) ------------
  timelines: { contactDays: 14, evaluationDays: 60, reevaluationYears: 3 }
};
