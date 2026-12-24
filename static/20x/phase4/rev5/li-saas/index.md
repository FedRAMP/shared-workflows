# Li-SaaS Conversion

Cloud service offerings with a historical FedRAMP Rev5 Li-SaaS Certification have been combined into the FedRAMP Class B Certification category pending a transition to the full FedRAMP Class B rules. FedRAMP will separately announce timelines for the retirement of Li-SaaS and a mandatory transition to full FedRAMP Class B Certification.

FedRAMP expects cloud service offerings to transition from a historical Li-Saas Certification to a full FedRAMP 20x Class B or C Certification. FedRAMP 20x is designed for many of the same use cases, the burden for maintaining a FedRAMP 20x Class B is much lower than a FedRAMP Rev5 Class B, and the FedRAMP 20x Certification type aligns better with typical private sector security programs.

> [!WARNING]
>
> **FedRAMP 20x Class B or C is preferred!**
>
> FedRAMP Rev5 is actively approaching end of life itself, with FedRAMP anticipating the release of end of life notification by the end of 2027 with the expectation that all cloud services will transition to FedRAMP 20x within the next few years. Please consider carefully before converting to a FedRAMP Rev5 Program Certification at CR26 Class B or C.

In rare cases, cloud services have invested heavily into a government-specific Rev5-based product platform and may not be well positioned to transition to FedRAMP 20x. This Rev5 Program Closeout Initiative is intended to help such Li-SaaS providers that have already invested in preparing for a full FedRAMP Class B or C Certification.

> [!CAUTION]
>
> **The FedRAMP Rev5 Class B Li-SaaS designation will be retired!**
>
> FedRAMP is planning for end of life for all current FedRAMP Rev5 Class B Li-SaaS Certifications by the end of 2027. Cloud service providers that wish to convert to a FedRAMP Rev5 Class B or C Program Certification have a limited window, after which they will be required to migrate to a FedRAMP 20x Certification.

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

Your offering must have held an active FedRAMP Li-SaaS (Class B) Certification between **January 2026 and December 2026**.

Conversion is available for **Rev5 Class B or Class C** only.

## Application Timelines

| Date | Action |
| --- | --- |
| April 26, 2027 | Final day for submitting an application for FedRAMP Certification |

## Delta Assessments

If you have recently completed an annual assessment for Li-SaaS, you do not have to do a full re-assessment to apply for Li-SaaS Conversion. You only need to have the deltas (new controls or rules that you're implementing for Class B or C) assessed, and may defer low risk control assessments until your next annual assessment if you have a good reason to do so.

## Application Process

FedRAMP expects all cloud services applying for a Program Certification under the Li-SaaS Conversion initiative to comply with the Consolidated Rules for 2026. This means you will need to submit an application by April 26, 2027.

> [!TIP]
>
> **Applying for FedRAMP Certification**
>
> Simply follow the [Applying for FedRAMP Certification](<https://www.fedramp.gov/2026/reference/fedramp-certification/#applying-for-fedramp-certification>) rules when you are ready to apply.

Most CR26 rulesets can be rapidly adopted without considerable investment or a new independent assessment. FedRAMP will allow applicants to apply using legacy rules in limited situations as long as the CR26 gaps are properly tracked as vulnerabilities and a Corrective Action Plan for migrating to each ruleset is in place.

The following quick references will help providers understand where to focus their effort in preparing an application.

> [!WARNING]
>
> **FedRAMP will be flexible in some cases depending on demonstrated progress and commitment.**
>
> We understand that some cloud services may have recently completed a legacy assessment against legacy Rev5 rules and it might not make sense to invest in a full reassessment at this time. Cloud services with active Li-SaaS Certifications may apply for a FedRAMP Rev5 Class B or C Certification with CR26 partially implemented as long as all gaps are tracked as vulnerabilities and Corrective Action Plans are supplied to address these gaps before the next assessment.

### Rulesets That Must Be Fully Implemented

| Ruleset | Grace Period for Corrective Action | Notes |
| --- | --- | --- |
| [MKT (Marketplace Listing)](<https://www.fedramp.gov/2026/reference/marketplace-listing/#general-provider-responsibilities>) | None | Make sure you have addressed all the updated Marketplace Listing rules that apply. |
| [CPO (Certification Package Overview)](<https://www.fedramp.gov/2026/reference/certification-package-overview/>) | None | You must address all applicable CPO rules in your application, but some aspects of CPO-CSO-OVR (Overview of the Cloud Service Offering) may not apply if there is a partial implementation in other areas. |
| [SCG (Secure Configuration Guide)](<https://www.fedramp.gov/2026/reference/secure-configuration-guide/>) | None | This has been mandatory since early 2026. |
| [MAS (Minimum Assessment Scope)](<https://www.fedramp.gov/2026/reference/minimum-assessment-scope/>) | None | Transition to the MAS from a historical boundary approach will benefit all cloud service providers with minimal negative impact. |
| [CMU (Cryptographic Module Use)](<https://www.fedramp.gov/2026/reference/cryptographic-module-use/>) | None | You're already doing this. |
| [VDR (Vulnerability Detection and Response)](<https://www.fedramp.gov/2026/reference/vulnerability-detection-and-response/>) | Grace Period Ends 2027-03-07 | The VDR/VER Migration Rules apply - submission with a VDR/VER Migration Progress Report that includes Corrective Action Plans may be accepted if the gaps are not excessive. |
| [VER (Vulnerability Evaluation and Reporting)](<https://www.fedramp.gov/2026/reference/vulnerability-evaluation-and-reporting/>) | Grace Period Ends 2027-03-07 | The VDR/VER Migration Rules apply - submission with a VDR/VER Migration Progress Report that includes Corrective Action Plans may be accepted if the gaps are not excessive. |
| [CCM (Collaborative Continuous Monitoring)](<https://www.fedramp.gov/2026/reference/collaborative-continuous-monitoring/>) | None | All applicable CCM rules should be addressed in the application, and you're already doing most of this (but now you get to do it quarterly instead of monthly!). |
| [AFC (Addressing FedRAMP Communication)](<https://www.fedramp.gov/2026/reference/addressing-fedramp-communication/>) | None | This has been mandatory since early 2026. |
| [IEC (Incident Evaluation and Communication)](<https://www.fedramp.gov/2026/reference/incident-evaluation-and-communication/>) | None | All applicable IEC rules should be addressed in the application, the updated rules should be easy to address. |
| [SCN (Significant Change Notification)](<https://www.fedramp.gov/2026/reference/significant-change-notification/>) | None | All applicable SCN rules should be addressed in the application, and hopefully you've already adopted this ruleset. |

### Rulesets That May Be Partially Implemented

| Ruleset | Grace Period for Corrective Action | Notes |
| --- | --- | --- |
| [FRC (FedRAMP Certification)](<https://www.fedramp.gov/2026/reference/fedramp-certification/>) | Until next annual assessment | You must address all applicable FRC rules in your application, but parts of some rules such as [FRC-CSO-PKG (FedRAMP Certification Package)](<https://www.fedramp.gov/2026/reference/fedramp-certification/#fedramp-certification-package>) may be partially implemented because the SDR ruleset may be partially implemented. In general, all other FRC rules should be addressable without rework. |
| [IVV (Independent Verification and Validation)](<https://www.fedramp.gov/2026/reference/independent-verification-and-validation/>) | Until next annual assessment | If you have already completed an assessment following the legacy assessment rules, that is sufficient for initial application, however all IVV rules must be addressed by the next annual assessment. If you haven't completed an assessment yet, a hybrid model that mostly follows the original model is acceptable if you are not ready for a modern IVV assessment. |
| [SDR (Security Decision Record)](<https://www.fedramp.gov/2026/reference/security-decision-record/>) | Until the next annual assessment | You must supply a Security Decision Record that addresses all FedRAMP Rules, however [SDR-CSF-CTF (Rev5 Controls)](<https://www.fedramp.gov/2026/reference/security-decision-record/#rev5-controls>) may be partially implemented as legacy implementations do not require the provider to include their own verification and validation processes; simply supply the information in your control narratives instead. |
| [CDS (Certification Data Sharing)](<https://www.fedramp.gov/2026/reference/certification-data-sharing/>) | Grace Period Ends 2028-02-01 | Trust Center rules are optional for initial application; all others are required. |
