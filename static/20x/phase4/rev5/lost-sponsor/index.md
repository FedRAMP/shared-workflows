# Lost Sponsor (Cohort 2)

If your offering lost its agency sponsor or completed an assessment in anticipation of sponsorship, you may qualify to apply directly to FedRAMP for Rev5 Program Certification in Lost Sponsor Cohort 2.

> [!TIP]
>
> **If you were already approved by FedRAMP for Lost Sponsor before November 2026 then you are in Cohort 1!**
>
> Cohort 1 Lost Sponsor applicants should continue to the follow the most recent instructions received from FedRAMP. The rules below, including CR26 compliance/etc., **do not apply to Cohort 1.** Thank you for participating in the Lost Sponsor initiative, carry on!

---

> [!NOTE]
>
> **Please do NOT email info@fedramp.gov with questions about the Rev5 Program Closeout!**
>
> FedRAMP is hosting an [Official Rev5 Program Closeout Q&A Megathread](<https://github.com/FedRAMP/community/discussions/203>) in our GitHub Community to ensure that all stakeholders have equal access to all information related to these initiatives.
>
> We kindly ask members of our community to post all questions related to this initiatives publicly so that FedRAMP can efficiently use our limited resources to address questions transparently without needing to constantly respond to variations on the same questions from different parties.

---

## Eligibility

Your offering must have met **at least one** of these conditions between January 2025 and December 2026:

- Your offering was Agency Auth In Process on the FedRAMP Marketplace and lost its agency sponsorship.
- Your offering completed a full FedRAMP assessment, including a Security Assessment Plan (SAP) and Security Assessment Report (SAR), under an informal agreement with an agency to initiate In Process status once the assessment was complete... but the agency wasn't able to follow through.

## Application Timelines

| Date | Action |
| --- | --- |
| December 15, 2026 | Pre-application window opens. |
| January 26, 2027 | Pre-application window closes. |
| March 26, 2027 | Final day for submitting an application for FedRAMP Certification |

> [!NOTE]
>
> **Already accepted?**
>
> If you have met with FedRAMP and been accepted into Lost Sponsor, you have completed the first step. Your Certification application is still due March 26.

## Pre-Application

You must schedule a discussion with FedRAMP to verify you are eligible to apply and notify us of your intent to submit an application for Program Certification:

- Use the "[\[CSPs\] Rev5 Lost Sponsor Form](<https://help.fedramp.gov/hc/en-us/requests/new?ticket_form_id=52061181133979>)" to begin the pre-application process - do **not** email info@.
- Stand by for FedRAMP to contact you and schedule a meeting to review your materials and discuss eligibility

## Application Process

FedRAMP expects all cloud services applying for a Program Certification under the Lost Sponsor initiative to comply with the Consolidated Rules for 2026. This means you will need to submit an application by March 26, 2027.

Most CR26 rulesets can be rapidly adopted without considerable investment or a new independent assessment. FedRAMP will allow applicants to apply using legacy rules in limited situations as long as the CR26 gaps are properly tracked as vulnerabilities and a Corrective Action Plan for migrating to each ruleset is in place.

The following quick references will help providers understand where to focus their effort in preparing an application.

> [!WARNING]
>
> **FedRAMP will be flexible in some cases depending on the amount of prior progress.**
>
> A cloud service that completed a full legacy Rev5 ATO process all the way down to the final signature but then lost the sponsor can request an initial Program Certification with Corrective Action Plans to adopt CR26 over the next year because they have already completed everything.
>
> A cloud service that lost their sponsor before finishing a full independent assessment or building a complete Certification Package would be expected to implement CR26 rules since they never completed the work against the legacy process.

### Rulesets That Must Be Fully Implemented

| Ruleset | Grace Period for Corrective Action | Notes |
| --- | --- | --- |
| [MKT (Marketplace Listing)](<https://www.fedramp.gov/2026/reference/marketplace-listing/#general-provider-responsibilities>) | None | Please ensure you have an Initial Implementation Phase listing in place if you are not otherwise listed on the Marketplace. |
| [CPO (Certification Package Overview)](<https://www.fedramp.gov/2026/reference/certification-package-overview/>) | None | You must address all applicable CPO rules in your application, but some aspects of CPO-CSO-OVR (Overview of the Cloud Service Offering) may not apply if there is a partial implementation in other areas. |
| [SCG (Secure Configuration Guide)](<https://www.fedramp.gov/2026/reference/secure-configuration-guide/>) | None | This has been mandatory since early 2026, you should already have it done. |
| [MAS (Minimum Assessment Scope)](<https://www.fedramp.gov/2026/reference/minimum-assessment-scope/>) | None | Transition to the MAS from a historical boundary approach will benefit all cloud service providers. |
| [CMU (Cryptographic Module Use)](<https://www.fedramp.gov/2026/reference/cryptographic-module-use/>) | None | This should already be baked into the cloud service offering's approach. |
| [VDR (Vulnerability Detection and Response)](<https://www.fedramp.gov/2026/reference/vulnerability-detection-and-response/>) | Grace Period Ends 2027-03-07 | The VDR/VER Migration Rules apply - submission with a VDR/VER Migration Progress Report that includes Corrective Action Plans may be accepted if the gaps are not excessive. |
| [VER (Vulnerability Evaluation and Reporting)](<https://www.fedramp.gov/2026/reference/vulnerability-evaluation-and-reporting/>) | Grace Period Ends 2027-03-07 | The VDR/VER Migration Rules apply - submission with a VDR/VER Migration Progress Report that includes Corrective Action Plans may be accepted if the gaps are not excessive. |
| [CCM (Collaborative Continuous Monitoring)](<https://www.fedramp.gov/2026/reference/collaborative-continuous-monitoring/>) | None | All applicable CCM rules should be addressed in the application. |
| [AFC (Addressing FedRAMP Communication)](<https://www.fedramp.gov/2026/reference/addressing-fedramp-communication/>) | None | This has been mandatory since early 2026. |
| [IEC (Incident Evaluation and Communication)](<https://www.fedramp.gov/2026/reference/incident-evaluation-and-communication/>) | None | All applicable IEC rules should be addressed in the application. |
| [SCN (Significant Change Notification)](<https://www.fedramp.gov/2026/reference/significant-change-notification/>) | None | All applicable SCN rules should be addressed in the application. |

### Rulesets That May Be Partially Implemented

| Ruleset | Grace Period for Corrective Action | Notes |
| --- | --- | --- |
| [FRC (FedRAMP Certification)](<https://www.fedramp.gov/2026/reference/fedramp-certification/>) | Until next annual assessment | You must address all applicable FRC rules in your application, but parts of some rules such as [FRC-CSO-PKG (FedRAMP Certification Package)](<https://www.fedramp.gov/2026/reference/fedramp-certification/#fedramp-certification-package>) may be partially implemented because the SDR ruleset may be partially implemented. In general, all other FRC rules should be addressable without rework. |
| [IVV (Independent Verification and Validation)](<https://www.fedramp.gov/2026/reference/independent-verification-and-validation/>) | Until next annual assessment | If you have already completed an assessment following the legacy assessment rules, that is sufficient for initial application, however all IVV rules must be addressed by the next annual assessment. |
| [SDR (Security Decision Record)](<https://www.fedramp.gov/2026/reference/security-decision-record/>) | Until the next annual assessment | You must supply a Security Decision Record that addresses all FedRAMP Rules, however [SDR-CSF-CTF (Rev5 Controls)](<https://www.fedramp.gov/2026/reference/security-decision-record/#rev5-controls>) may be partially implemented as legacy implementations do not require the provider to include their own verification and validation processes; simply supply the information in your control narratives instead. |
| [CDS (Certification Data Sharing)](<https://www.fedramp.gov/2026/reference/certification-data-sharing/>) | Grace Period Ends 2028-02-01 | Trust Center rules are optional for initial application; all others are required. |
