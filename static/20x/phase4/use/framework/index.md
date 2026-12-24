# FedRAMP Cloud Authorization Management Framework (2026 Pilot Edition)

| Version | CR27.v01 |
| ---: | :--- |
| **Released** | Thu Dec 10 11:18:08 EST 2026 |
| **Expires** | July 31, 2027<br>Participating agencies must update to the latest version prior to July 31, 2027. |
| **Distributed From** | FedRAMP 20x Phase 4 Agency Cloud Use Pilot: [https://www.fedramp.gov/20x/phase4/use](<https://www.fedramp.gov/20x/phase4/use>) |
| **Web Version** | [https://www.fedramp.gov/20x/phase4/use/framework](<https://www.fedramp.gov/20x/phase4/use/framework>) |
| **Structured Text Version (for LLMs)** | [https://www.fedramp.gov/20x/phase4/use/framework/index.md](<https://www.fedramp.gov/20x/phase4/use/framework/index.md>) |
| **Authority** | [The FedRAMP Authorization Act](<https://www.fedramp.gov/2026/authority/law/>) *(44 USC § 3607 - 3616, established in Subtitle I, Title LIX, Subtitle C, Section 5921 of [Public Law 117-263 - James M. Inhofe National Defense Authorization Act for Fiscal Year 2023](<https://www.govinfo.gov/app/details/PLAW-117publ263>))*<br><br>[OMB Memorandum M-24-15](<https://www.fedramp.gov/2026/authority/m-24-15/>) *Modernizing the Federal Risk and Authorization Management Program (FedRAMP)* |
| **Applicability** | Applies to the use of a FedRAMP 20x or FedRAMP Rev5 Certified cloud services in a new or renewed federal information system by any federal agency participating in the 20x Phase 4 Agency Use Pilot from January to July 2027. Use of this framework is optional until finalized. Future applicability of the finalized framework will be determined in coordination with OMB. |

## **Background and Purpose**

This paper proposes an updated approach to federal agency cloud authorization and management, aligned with the updated requirements for agencies in the 2022 FedRAMP Authorization Act[^/20x/phase4/use/framework/#1] and OMB Memorandum M-24-15[^/20x/phase4/use/framework/#2]. The FedRAMP Cloud Authorization Management Framework (CAMF) helps agencies meet their regulatory and statutory compliance requirements under FISMA et al while increasing the speed, effectiveness, and transparency of cloud service authorization.

Traditionally, external cloud services have been assessed as if they are a federal information system and receive a standalone ATO as if the Authorizing Official is responsible for the operation of the third-party service. However, the Authorizing Official has no actual authority over or responsibility for the operation of the underlying external service itself; the authority and responsibility remain with the cloud service provider and the security expectations are enforced via contract. The Authorizing Official remains responsible for the security of federal information in the cloud service and the Cloud Authorization Management Framework provides a structured assurance process to discharge this responsibility.

The Cloud Authorization Management Framework defines a new agency Cloud Service Authorization process for assessing and authorizing the use of a cloud service, consistent with NIST guidance, that is separate from the agency information system Authorization to Operate (ATO) and the cloud service provider's FedRAMP Certification. The Framework extends traditional FISMA guidance to include special considerations relevant to cloud services and helps agencies prioritize assessment activities. The Cloud Service Authorization is designed to document the assessment and authorization requirements for using the external cloud service within an agency information system.

Agencies will follow the Cloud Service Authorization process to document the formal risk review and determination of the cloud service based on the materials provided in the FedRAMP Certification. The Cloud Service Authorization will document the risks identified and any mitigations required by the agency. The Cloud Service Authorization will be referenced within related control records of the agency's System Security Plan for their related agency information system(s).

This process is developed under the authority and responsibility granted to the General Services Administration in 44 USC § 3609 (a)[^/20x/phase4/use/framework/#3], pursuant to the guidance issued in OMB Memorandum M-24-15, and is consistent with FISMA and OMB Circular A-130. FedRAMP Certification Packages are presumed adequate for use by agencies to meet their statutory and regulatory requirements under FISMA et al under 44 USC § 3613 (e)[^/20x/phase4/use/framework/#4]; this process supplies best practices to use these materials effectively.

### Significant Changes to FedRAMP

The FedRAMP Authorization Act established FedRAMP to accelerate the adoption of secure cloud services by providing "a standardized, reusable approach to security assessment and authorization for cloud computing products and services that process unclassified information used by agencies."[^/20x/phase4/use/framework/#5] This established new statutory authorities and responsibilities for FedRAMP, subject to guidance from the Director of OMB, to ensure FedRAMP was implemented in alignment with FISMA and related OMB guidance.

The FedRAMP-specific guidance supplied by the Director of OMB in Memorandum M-24-15 to supplement Circular A-130 for cloud services opens with a clear and explicit charge that FedRAMP must change: "FedRAMP has provided significant value to date, but the program must change to meet the needs of Federal agencies and the evolving cloud marketplace."[^/20x/phase4/use/framework/#6]

The same guidance explains repeatedly what changes must occur:

- "FedRAMP is a security program that should, in consultation with industry and security experts across the Federal Government, focus Federal agencies and CSPs on the most impactful security features that protect Federal agencies from the most salient threats... FedRAMP is a bridge between industry and the Federal Government, and is expected to thoughtfully navigate situations where unthinking adherence to standard agency practices in a commercial cloud environment could lead to unexpected or undesirable security outcomes."
- "FedRAMP should not incentivize or require commercial cloud providers to create separate, dedicated offerings for Federal use, whether through its application of Federal security frameworks or other program operations."
- "FedRAMP is designed to enable use of innovative cloud technologies by Federal agencies in a way that appropriately manages risks. Accordingly, the FedRAMP \[Certification\] process should not only require CSPs to demonstrate security capabilities that meet the expectations of Federal agencies, but should also recognize the value of newer industry practices that offer alternative implementation methods that improve security and/or compensate for controls that would ordinarily be required."
- "FedRAMP is encouraged to develop a framework that... Redesigns the process for overseeing changes to cloud computing products and services to one that primarily monitors the CSP's change process itself, rather than individual changes."
- "FedRAMP is encouraged to develop a framework that... Avoids promoting the division of cloud services into commercially-focused and Government-focused instances. In general, to encourage both security and agility, Federal agencies should use the same infrastructure relied on by the rest of CSPs' commercial customer base."

FedRAMP has invested considerable effort over the past 2 years since OMB Memorandum M-24-15, setting into motion a complete transformation of the industry-facing aspects of the program. The Cloud Authorization Management Framework Pilot will continue this transformation through government-wide development and testing of updated procedures for agency use of cloud services under the updated FedRAMP.

Rev5 and 20x Certifications are converging on the same model: Certification Classes, Collaborative Continuous Monitoring through Ongoing Certification reports and Quarterly Reviews, and Certification Data that the provider maintains and shares directly with agencies. Many agencies have struggled to keep pace with these changes due to a lack of resources in the current operating environment, and still treat a FedRAMP package as a static set of documents to review, copy into agency System Security Plan, or supplement with agency-specific requirements on the provider. That is the duplicative work the presumption of adequacy in 44 USC § 3613 (e) is meant to end.

Inspectors General and the Government Accountability Office also continue to cite agencies for not monitoring the cloud services they use in spite of clear instructions in M-24-15 that they retain this responsibility[^/20x/phase4/use/framework/#7]. Agencies need one consistent way to use any FedRAMP Certification, document their own risk decisions, and monitor certified services over time, regardless of Certification Path or Type. This is especially important in the current operating environment.

The Cloud Authorization Management Framework provides guidance for agencies to update their policies and procedures in response to the transformation of FedRAMP. These updated policies and procedures will better meet the needs of agencies in an evolving cloud marketplace and ensure that agencies are responsive to changes in federal use of cloud services and the related statutory and regulatory environment. The Cloud Authorization Management Framework helps agencies align with an updated FedRAMP and maintain that alignment as FedRAMP is continuously updated.

## **Cloud Authorization Management Framework Overview**

This framework introduces a new process for agency review and reuse of FedRAMP Certifications, as required by the FedRAMP Authorization Act. This authorization process is related to but distinct from the Authorization to Operate (ATO) process and is referred to as the **Cloud Service Authorization** (CSA) process.

A Cloud Service Authorization is a determination by an authorizing official or their delegate that the protections documented in a FedRAMP Certification Package for a particular cloud service offering are commensurate with the risk and magnitude of the harm that is likely to result from unauthorized access, use, disclosure, disruption, modification, or destruction of the cloud service offering or the agency customer information it handles.[^/20x/phase4/use/framework/#8] This determination is made in the context of the specific federal information that the cloud service will handle, the specific agency use case(s), the agency's configuration of the cloud service, and the compensating controls that the agency deploys to secure their use of the cloud service.

Cloud Service Authorizations are intended to be used in support of the agency's development of a federal information system following FIPS 199, FIPS 200 and the OMB A-130. These and other statutory and regulatory requirements define the agency's responsibility for managing risk. The Cloud Service Authorization will be referenced by the Authorizations to Operate and System Security and Privacy Plans for related federal information systems to show that the agency has met these obligations with regard to the cloud services used in their information systems.

In some instances, the cloud service may represent the majority of the federal information system. In other cases it may be only a small part. Regardless of the role the cloud service plays in the information system, the Cloud Service Authorization is the mechanism by which the risk of using the cloud service is reviewed and accepted. And the Cloud Authorization Management Framework is the process by which the agency can ensure the external cloud service is implemented, operated, and monitored securely and safely.

## **Alignment with the Risk Management Framework**

Agencies must follow the system life cycle approach documented in the NIST SP 800-37 Risk Management Framework (RMF)[^/20x/phase4/use/framework/#9] to meet statutory and regulatory requirements in the development and oversight of agency information systems.

If an external cloud service within the scope of FedRAMP will be used in the agency information system, they should ALSO complete the following additional tasks in each phase of the RMF process:

| RMF Step | Cloud Authorization Management Framework Tasks |
| :--- | :--- |
| Step 1: Prepare | Determine if the agency will likely use cloud services in the agency information system. |
| Step 2: Categorize | Determine how the cloud service would likely be used (use cases) and what specific information would likely be handled by cloud services. Use this to determine the target FedRAMP Certification Class of cloud services to be used in the information system.<br><br>*Note: Information in cloud services may have different FIPS 199 security categorizations than the overall FIPS 200 impact level of the agency information system.* |
| Step 3: Select | Document the security capabilities that cloud services must provide for each use case, derived from the selected and tailored control baseline, using the Cloud Security Capabilities Worksheet or by selecting and tailoring a control baseline. *Note: Refer to the CAMF supplemental materials for the latest version of the Cloud Security Capabilities Worksheet.* |
| Step 4: Implement | Follow the Cloud Authorization Management Framework's Cloud Service Authorization steps to assess the security of cloud services using the FedRAMP Certification materials. This process will include: configure and deploy the cloud service, integrate with agency support systems, document the accepted risks, determine ongoing monitoring requirements, and implement overall agency information system controls (including compensating controls for the cloud service, if applicable). Cloud Service Authorization should be completed prior to completing the RMF Implement Step. *Note: The Cloud Service Authorization Steps are provided below, in this document.* |
| Step 5: Assess | Ensure that the cloud service is properly configured and implemented. Do **NOT** re-assess the security capabilities of the underlying cloud service itself that was performed for the Cloud Service Authorization, only assess the agency-configured implementation and any mitigating controls operated by the agency. *Note: Use the Secure Configuration Guide supplied by the cloud service to design a service-specific secure configuration.* |
| Step 6: Authorize | If authorized, notify FedRAMP that a Cloud Service Authorization has been included in an agency Authorization to Operate. *Note: Documented with instructions in the Consolidated Rules for 2026 as [AGU-AGC-NAA (Notify FedRAMP After Authorization)](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#notify-fedramp-after-authorization>)* |
| Step 7: Monitor | Ensure that the agency's configuration of the cloud service is continuously operated as documented by the agency's risk management decisions, and follow the expectations documented in the Cloud Service Authorization to maintain ongoing situational awareness about the security and privacy posture of the cloud service offering itself. *Note: Agencies should invest less effort and resources into the oversight of low risk services, but more effort and resources into the oversight of high risk services.* |

## **Cloud Service Authorization Steps**

A Cloud Service Authorization follows an abbreviated sub-cycle of the Risk Management Framework that takes place during the Implement & Monitor Steps. Each of these stages are described below.

![Cloud Service Authorization Steps](<https://www.fedramp.gov/20x/phase4/use/framework/CAMF-ring.svg>)

### Risk Management Framework - Implement Step

The Cloud Service Authorization tasks during the **Risk Management Framework Implement Step** are:

| CSA Step | Tasks |
| :--- | :--- |
| Review | Review FedRAMP Certification materials for candidate cloud service offerings and compare them against the agency's expected cloud security capabilities to determine if the cloud service provides sufficient protection. Determine if compensating controls, specific feature requests, or other requirements can offset any gaps in protection. Engage with the cloud service provider directly to understand their offering, business goals and assumptions. Engage with FedRAMP and other agency users of the cloud service offering for secondary opinions and additional information to help in a determination. *Note: Refer to the CAMF supplemental materials for the latest version of the Cloud Security Capabilities Worksheet.* |
| Approve or Deny | **Approval of Cloud Service Authorization**: Document the reasons for the approval and the expectations for implementation and ongoing monitoring. Include documentation of any critical compensating controls that must be in place and any monitoring of particularly sensitive aspects of the cloud service offering. Outline the requirements and expectations for deployment and any special contract requirements. **Denial of Cloud Service Authorization**: Document the reasons for denial and share with FedRAMP if the denial is related to inadequacies in the FedRAMP Certification materials. *Note: Agencies must follow [AGU-AGC-NAI](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#notify-additional-information-requests>) and [AGU-AGC-NAR](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#no-additional-security-requirements>) and any other applicable [Agency Use Rules](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#agency-use-of-fedramp-certified-cloud-services>) as determined by the agency in this step.* |
| Deploy | Complete the deployment of the cloud service offering within the agency information system, ensuring it is configured properly and that the configuration is documented within the information system's System Security Plan. |

### Risk Management Framework - Monitor Step

The Cloud Service Authorization tasks during the **Risk Management Framework Monitor Step** are:

| CSA Step | Tasks |
| :--- | :--- |
| Observe | Ensure that changes in risk and security posture of the cloud service (including features and capabilities that might impact existing decisions), provided in ongoing FedRAMP Collaborative Continuous Monitoring, are monitored as appropriate within the overall monitoring of the agency information system. *Note: Agencies will at a minimum use [AGU-USE-NFC](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#notify-fedramp-of-monitoring-concerns>), [AGU-USE-ROR](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#review-ongoing-certification-reports>), [AGU-USE-NPC](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#designate-senior-official>), and [AGU-USE-DSO](<https://www.fedramp.gov/2026/agencies/rules/agency-use/#designate-senior-official>) in this step.* |

## **Shared Responsibilities**

External cloud services almost always follow the same path for shared responsibilities - the provider is responsible for ongoing security of all aspects of the service that are not configurable by the agency, while the agency is always responsible for securely configuring and operating the service while monitoring its use of the service. FedRAMP is always responsible for ensuring that providers supply sufficient assurance materials and meet ongoing FedRAMP Certification requirements.

Agencies should be aware that FedRAMP does not establish agreements or contracts with cloud service providers. Agencies with established contracts have more options to enforce specific behaviors with cloud service providers than FedRAMP, especially if a cloud service provider may be violating their contract. FedRAMP's only lever is to take administrative action generally limited to the revocation of FedRAMP Certification.

### FedRAMP Certification (Commercial & Commercial GovCloud)

Under the Cloud Authorization Management Framework, agencies do not play a direct role in FedRAMP Program Certification for commercial services including those that offer a distinct service exclusively for government tenants (often referred to as a commercial GovCloud).

| FedRAMP | Cloud Service Provider |
| :--- | :--- |
| Develops, coordinates, and implements the cloud security assessment and assurance rules. | Follows the FedRAMP rules to make commitments and provide assessment and assurance materials. |
| Reviews applications for FedRAMP Certification and grants or denies FedRAMP Certification. | Obtains and maintains FedRAMP Certification. |
| Regularly updates FedRAMP rules based on emerging trends and risks. | Regularly adopts updated FedRAMP rules. |
| Develops and maintains relationships with industry, especially industry trade associations, to better understand the needs and expectations of the private sector. | Supplies feedback, updates, questions, and supports partnerships to improve government-wide security. |
| Sets high-level requirements for machine-readable formatting and data structures to optimize automation. | Implements machine-readable formatting and data structures necessary to share assurance data that is optimized for automation. |
| Provides guidance for the use of independent assessment services to improve the quality and accuracy of assurance materials. | Follows guidance in the use of independent assessment services to improve the quality and accuracy of assurance materials. |
| Engages frequently with the public in various forms on all changes to FedRAMP. | Complains about FedRAMP all of the time and asks it to do everything for agencies. |

### Cloud Service Authorization

| FedRAMP | Cloud Service Provider | Agency |
| :--- | :--- | :--- |
| Provides the process for agencies to follow, including guidance, templates, and best practices. | Supports agencies through assurance engineering and customer support during the process. | Follows the Cloud Service Authorization process to assess, document, and accept or reject the risk of using the cloud service. |
| Provides best practices on acquisition contract terms related to security & compliance for cloud services. | Agrees or rejects the contract terms proposed by the agency. | Uses contract terms to enforce cloud service provider responsibility for meeting FedRAMP Certification and any other special requirements. |
| Collects information from agencies when the materials in the FedRAMP Certification Package are insufficient for the agency's determination. | Decides whether or not to provide additional information to complete the customer acquisition. | Notifies FedRAMP when they determine the FedRAMP Certification Package materials are insufficient. |
| Provides a base level of continuous monitoring for all Program Certified cloud service providers to ensure they are meeting requirements and to identify trends or other concerns. | Supplies continuous monitoring materials that are optimized for the customer experience to all necessary parties. | Monitors the supplied continuous monitoring materials, as documented in the Cloud Service Authorization commensurate with the risk, to maintain awareness of any changes to circumstances that require an update to the risk determination of the Cloud Service Authorization. |
| Through the Technical Advisory Group, provides direct guidance and advice to agencies adopting specific cloud services and coordinates multi-agency Cloud Service Authorizations for high-demand products with industry. | Works with FedRAMP to supply assurance engineering resources to support any multi-agency Cloud Service Authorization activities. | Leverages the Technical Advisory Group to understand the full scope and concerns of a FedRAMP Certification decision and to accelerate multi-agency adoption of critical services. |
| Tracks overall agency use based on information provided by agencies and cloud service providers. | Supplies FedRAMP with information about agency customers and usage as needed. | Supplies FedRAMP with information about agency usage as needed. |

### Agency Authorization to Operate

| FedRAMP | Agency | Cloud Service Provider |
| :--- | :--- | :--- |
| Supplies the modular Information Security Program policy templates, a Cloud Default Customer Responsibility Workbook and the Cloud Security Capabilities Worksheet to help agencies meet their obligations. | Follows the statutory and regulatory requirements to develop and deploy secure agency information systems, including FIPS 199, FIPS 200, the OMB A-130, the Risk Management Framework, and the Cloud Authorization Management Framework. | N/A |
| Provides requirements and enforcement for the Secure Configuration Guide that cloud service providers supply. | Uses the Secure Configuration Guide to securely implement and configure any leveraged cloud services, and document the related controls and enforcement. | Supplies the Secure Configuration Guide and associated capabilities for agencies to use. |
| Supplies the Cloud Information Security Continuous Monitoring Program policy templates to help agencies meet their obligations. | Follows their Cloud Information Security Continuous Monitoring policy to monitor the overall information system operated by the agency that uses cloud services. | N/A |

### Agency Sponsored FedRAMP Certification

To ensure a consistent process across the federal government and for all cloud service providers, FedRAMP will no longer recognize agency "sponsored" FedRAMP Certifications after June 11, 2027. An agency that is interested in using a cloud service that does not have a FedRAMP Certification may require that service to obtain a FedRAMP Certification directly from FedRAMP as part of a conditional award. In these cases FedRAMP recommends that agencies encourage progressive certification, requiring a FedRAMP Class A or B Certification for initial testing and onboarding with an upgrade to FedRAMP Class C or D being required based on timelines for full operating capacity of the agency information system (if applicable).

## **Cloud Authorization Management Framework Supplemental Materials**

The Cloud Authorization Management Framework will be supplemented by the following materials, to be developed and refined throughout the Pilot:

1. Modular Information Security Program & Information Security Continuous Monitoring Program policy templates for integrating the FedRAMP Cloud Authorization Management Framework into official agency procedures.
2. Templates for Cloud Service Authorizations, including human-readable and machine-readable versions.
3. A FedRAMP Cloud Default Customer Responsibility Workbook to help agencies select and tailor controls for federal information systems that use cloud services.
4. A simple Cloud Security Capabilities Worksheet to help agencies select, tailor, and assess the security capabilities of cloud services to ensure they are commensurate with the protection needed by the agency.

These materials will help agencies consistently and effectively meet their statutory and regulatory requirements for the use of cloud services without needing to separately develop and interpret processes and procedures to follow the FedRAMP process.

Supplemental materials will be provided on the [FedRAMP 20x Phase 4 - Agency Use Pilot](<https://www.fedramp.gov/20x/phase4/use/>) web page at [https://www.fedramp.gov/20x/phase4/use/](<https://www.fedramp.gov/20x/phase4/use/>). These materials will likely be updated based on agency feedback more frequently during the pilot.

## **Next Steps for Adoption**

The FedRAMP Cloud Authorization Management Framework will be piloted with interested agencies to ensure this approach meets agency needs and provides an appropriately reusable policy framework. This pilot will operate from January 2027 to the end of July 2027. Formal final guidance will be approved by OMB and released prior or shortly after the expiration of this pilot based on pilot outcomes.

FedRAMP will provide additional support for each pilot participant, including guided implementation meetings and feedback sessions along with a directly assigned liaison from the FedRAMP PMO during the implementation phase.

FedRAMP is also offering an embedded rotational training opportunity for interested agencies by accepting fully reimbursable detail assignments to FedRAMP from agencies. Participants will be expected to work 24-32 hours per week with FedRAMP for 3-6 months and will participate directly in reviews and oversight while receiving training from the FedRAMP team on the full review process and the FedRAMP Cloud Authorization Management Framework.

Participating agencies should use the CAMF and supplemental materials in conjunction with the applicable FedRAMP Consolidated Rules, including Agency Use, Collaborative Continuous Monitoring, and Vulnerability Evaluation and Reporting. Agencies **must** also maintain agency-wide policy aligned with M-24-15.

The details of the pilot will change over time. Please see the [FedRAMP 20x Phase 4 - Agency Use Pilot](<https://www.fedramp.gov/20x/phase4/use/>) web page at [https://www.fedramp.gov/20x/phase4/use/](<https://www.fedramp.gov/20x/phase4/use/>) for details.

[^/20x/phase4/use/framework/#1]: The FedRAMP Authorization Act: [https://www.fedramp.gov/2026/authority/law/](<https://www.fedramp.gov/2026/authority/law/>)

[^/20x/phase4/use/framework/#2]: OMB Memorandum M-24-15: [https://www.fedramp.gov/2026/authority/m-24-15/](<https://www.fedramp.gov/2026/authority/m-24-15/>)

[^/20x/phase4/use/framework/#3]: 44 USC § 3609 (a) The Administrator shall - (1) in consultation with the Secretary, develop, coordinate, and implement a process to support agency review, reuse, and standardization, where appropriate, of security assessments of cloud computing products and services, including, as appropriate, oversight of continuous monitoring of cloud computing products and services, pursuant to guidance issued by the Director pursuant to section 3614; ... (3) develop and publish templates, best practices, technical assistance, and other materials to support the authorization of cloud computing products and services and increase the speed, effectiveness, and transparency of the authorization process, consistent with standards and guidelines established by the Director of the National Institute of Standards and Technology and relevant statutes; ... (7) coordinate with the FedRAMP Board, the Director of the Cybersecurity and Infrastructure Security Agency, and other entities identified by the Administrator, with the concurrence of the Director and the Secretary, to establish and regularly update a framework for continuous monitoring under section 3553;

[^/20x/phase4/use/framework/#4]: 44 USC § 3613 (e) (1) In general.--The assessment of security controls and materials within the authorization package for a FedRAMP \[Certification\] shall be presumed adequate for use in an agency authorization to operate cloud computing products and services.

[^/20x/phase4/use/framework/#5]: 44 USC § 3608 Federal Risk and Authorization Management Program

[^/20x/phase4/use/framework/#6]: OMB Memorandum M-24-15 Section II. Vision

[^/20x/phase4/use/framework/#7]: OMB Memorandum M-24-15 Section VII. Roles and Responsibilities, (d) Agencies: "To further strengthen the FedRAMP program, each agency must: ... (5) Continuously diagnose and mitigate against cyber threats and vulnerabilities associated with usage of cloud service offerings; ... (10) Regularly review continuous monitoring materials provided by CSPs, and provide timely and actionable feedback as necessary to manage risk to the Government."

[^/20x/phase4/use/framework/#8]: 44 USC § 3554 (a) (1) (A) aka FISMA et al

[^/20x/phase4/use/framework/#9]: https://csrc.nist.gov/pubs/sp/800/37/r2/final
