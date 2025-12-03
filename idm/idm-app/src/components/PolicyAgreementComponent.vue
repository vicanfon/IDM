<template>
  <div v-if="visible" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Policy Agreement</h3>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <div class=WordSection1>
          <h1>
            <a name=X6578c2d1a5b878a735036df34dfae3863bebc47>
              {{ entity.request.dataspace.name }} - Data Consumer Agreement
            </a>
          </h1>
          <p class=FirstParagraph>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                Agreement Version:
              </b> 1.0 <b> Effective Date:</b> {{ fnFormatDate(entity.createdAt) }}
            </span>
          </p>

          <p class=MsoBodyText><span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'><b>Between:</b></span></p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                {{ entity.approve.dataspace.name  }}
              </b> (hereinafter referred to as "Dataspace Provider"),
              a [Legal Entity Type, e.g., company, organization] registered under the laws of
              [Jurisdiction], with its principal place of business at [Address].
            </span>
          </p>

          <p class=MsoBodyText><span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'><b>And:</b></span></p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                {{ entity.request.dataspace.name  }}
              </b> (hereinafter referred to as "Data Consumer"), a
              [Legal Entity Type, e.g., company, organization] registered under the laws of
              [Jurisdiction], with its principal place of business at [Address].
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              Collectively referred to as the "Parties".
            </span>
          </p>

          <p class=MsoBodyText><span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'><b>Preamble:</b></span></p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              WHEREAS, the Dataspace Provider operates and manages an agrifood dataspace (hereinafter
              referred to as the "Dataspace") facilitating the secure and governed exchange
              of data among participants in the agrifood sector.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              WHEREAS, the Data Consumer wishes to access and utilize certain data available within
              the Dataspace for [Specify Purpose, e.g., research, product development, market
              analysis, operational efficiency improvements].
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              WHEREAS, the Parties wish to define the terms and conditions under which the Data
              Consumer may access and use data from the Dataspace.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              NOW,
              THEREFORE, in consideration of the mutual covenants and agreements set forth
              herein, and for other good and valuable consideration, the receipt and
              sufficiency of which are hereby acknowledged, the Parties agree as follows:
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                1. Definitions
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              In this Agreement, unless the context otherwise requires, the following terms
              shall have the meanings ascribed to them:
            </span>
          </p>

          <div class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo2'>
            <ul>
              <li>
                <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                  <b>"Agreement"</b>: This Data Consumer
                  Agreement, including all schedules and annexes attached hereto, as may be
                  amended from time to time.
                </span>
              </li>
              <li>
                <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                  <b>"Data"</b>: Any information, datasets, or
                  data streams made available to the Data Consumer through the Dataspace, as
                  further specified in Annex A (Data Specification).
                </span>
              </li>
              <li>
                <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                  <b>"Data Provider(s)"</b>: The entity or
                  entities that originally own or have the right to share the Data made available
                  through the Dataspace.
                </span>
              </li>
              <li>
                <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
                  <b>"Dataspace Policies"</b>: The rules,
                  guidelines, and technical standards governing the use of the Dataspace, as
                  published and updated by the Dataspace Provider from time to time.
                </span>
              </li>
              <li>
                <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
                  <b>"Confidential Information"</b>: Any
                  information disclosed by one Party to the other, whether orally or in writing,
                  that is designated as confidential or that reasonably should be understood to
                  be confidential given the nature of the information and the circumstances of
                  disclosure.
                </span>
              </li>
              <li>
                <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
                  <b>"Permitted Purpose"</b>: The specific
                  purpose(s) for which the Data Consumer is authorized to access and use the
                  Data, as defined in Section 3.
                </span>
              </li>
              <li>
                <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
                  <b>"Intellectual Property Rights"</b>: All
                  patents, copyrights, moral rights, trademarks, trade secrets, and any other
                  form of intellectual property rights recognized in any jurisdiction.
                </span>
              </li>
            </ul>
          </div>

          <p class=FirstParagraph>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                2. Scope of Agreement
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              2.1.
              This Agreement governs the access to and use of Data by the Data Consumer from
              the Dataspace. <br />
              2.2. The Data Consumer agrees to comply with all applicable
              Dataspace Policies, which are incorporated by reference into this Agreement. In
              case of conflict between this Agreement and the Dataspace Policies, this
              Agreement shall prevail unless explicitly stated otherwise in the Dataspace
              Policies.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                3.
                Permitted Purpose and Use of Data
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              3.1.
              The Data Consumer is granted a non-exclusive, non-transferable, revocable right
              to access and use the Data solely for the following Permitted Purpose(s): *
              [Clearly describe the specific purpose(s). E.g., "To conduct market trend
              analysis for crop X within region Y."] * [Add more purposes if applicable] <br />
              3.2.
              The Data Consumer shall not use the Data for any purpose other than the
              Permitted Purpose(s) without the prior written consent of the Dataspace
              Provider and, where applicable, the relevant Data Provider(s). <br />
              3.3. <b>
                Restrictions on Use:
              </b> The Data Consumer shall: * Not attempt to re-identify any
              anonymized or pseudonymized individuals from the Data. * Not sell, lease,
              sublicense, distribute, or otherwise make the Data available to any third
              party, unless explicitly permitted in Annex A or by prior written consent. *
              Not use the Data in any way that is unlawful, harmful, or infringes upon the
              rights of any third party, including Data Providers. * Not use the Data to
              create derivative products or services that compete directly with the offerings
              of the Data Provider(s) without explicit consent. * Comply with any specific
              usage restrictions or conditions associated with particular datasets as
              communicated by the Dataspace Provider.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>4. Access and Security</b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              4.1.
              The Dataspace Provider will provide the Data Consumer with the necessary
              credentials and means to access the agreed-upon Data within the Dataspace. <br />
              4.2.
              The Data Consumer is responsible for maintaining the confidentiality of its
              access credentials and for all activities that occur under its account. <br />
              4.3.
              The Data Consumer shall implement and maintain appropriate technical and
              organizational security measures to protect the Data from unauthorized access,
              use, disclosure, alteration, or destruction, consistent with industry best
              practices and applicable laws. These measures shall be no less protective than
              those used by the Data Consumer to protect its own confidential information of
              a similar nature.  <br />
              4.4. In the event of any suspected or actual security breach
              or unauthorized access to Data, the Data Consumer shall promptly notify the
              Dataspace Provider and cooperate fully in any investigation and remediation
              efforts.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                5.
                Data Quality and Disclaimers
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              5.1.
              The Dataspace Provider facilitates access to Data but does not guarantee the
              accuracy, completeness, timeliness, or fitness for a particular purpose of the
              Data provided by Data Providers. <br />
              5.2. The Data is provided "AS IS" and "AS
              AVAILABLE" without any warranties of any kind, express or implied, including
              but not limited to warranties of merchantability, non-infringement, or fitness
              for a particular purpose. <br />
              5.3. The Data Consumer acknowledges that the Data
              originates from various Data Providers and that the Dataspace Provider is not
              responsible for the content or quality of such Data.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>6. Fees and Payment (If Applicable)</b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              6.1.
              The Data Consumer shall pay any applicable fees for accessing and using the
              Data as set forth in Annex B (Fees and Payment Terms) or as otherwise agreed in
              writing between the Parties. <br />
              6.2. [Details on payment terms, invoicing, late
              payment penalties, etc.]
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                7.
                Intellectual Property Rights
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              7.1.
              The Data Consumer acknowledges that all Intellectual Property Rights in and to
              the Data remain with the respective Data Provider(s) or their licensors. <br />
              7.2.
              This Agreement does not grant the Data Consumer any Intellectual Property
              Rights in the Data, except for the limited right to use the Data in accordance
              with the Permitted Purpose. <br />
              7.3. Any insights, analyses, or derivative works
              created by the Data Consumer based on the Data (that do not contain or reveal
              the original Data in a disaggregated or identifiable form) shall be the
              property of the Data Consumer, unless otherwise agreed. However, the Data
              Consumer shall not claim any ownership over the underlying Data itself.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                8.
                Confidentiality
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              8.1.
              Each Party agrees to keep confidential all Confidential Information received
              from the other Party and to use such Confidential Information only for the
              purposes of this Agreement. <br />
              8.2. The obligations of confidentiality shall not
              apply to information that: * Is or becomes publicly known through no wrongful
              act of the receiving Party. * Was in the receiving Party's lawful possession
              prior to disclosure. * Is lawfully disclosed to the receiving Party by a third
              party without restriction on disclosure. * Is independently developed by the
              receiving Party without use of or reference to the disclosing Party's
              Confidential Information. <br />
              8.3. A Party may disclose Confidential Information if
              required by law, regulation, or court order, provided that the disclosing Party
              gives the other Party prompt written notice of such requirement (if legally
              permissible) and cooperates in seeking a protective order.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                9.
                Compliance with Laws and Regulations
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              9.1.
              The Data Consumer shall comply with all applicable laws, regulations, and
              ethical guidelines relating to data privacy, data protection (e.g., GDPR, CCPA,
              etc.), and the use of information in connection with this Agreement. <br />
              9.2. The
              Data Consumer shall ensure that its use of the Data, particularly any personal
              data, is lawful and has a valid legal basis.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                10.
                Liability and Indemnification
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              10.1.
              To the maximum extent permitted by law, the Dataspace Provider shall not be
              liable for any indirect, incidental, special, consequential, or punitive
              damages, or any loss of profits or revenues, whether incurred directly or
              indirectly, or any loss of data, use, goodwill, or other intangible losses,
              resulting from: * The Data Consumer's access to or use of or inability to
              access or use the Dataspace or Data. * Any conduct or content of any third
              party on the Dataspace. * Unauthorized access, use, or alteration of the Data
              Consumer's transmissions or content. <br />
              10.2. The Dataspace Provider's total
              aggregate liability to the Data Consumer under this Agreement for any and all
              claims shall not exceed [Specify Amount, e.g., the total fees paid by the Data
              Consumer in the preceding 12 months, or a nominal sum if no fees are paid].<br />
              10.3. The Data Consumer agrees to indemnify, defend, and hold harmless the
              Dataspace Provider, its affiliates, officers, directors, employees, and agents
              from and against any and all claims, liabilities, damages, losses, costs, and
              expenses (including reasonable attorneys' fees) arising out of or in connection
              with: * The Data Consumer's breach of this Agreement. * The Data Consumer's use
              of the Data in violation of the Permitted Purpose or applicable law. * Any
              claim that the Data Consumer's use of the Data infringes the Intellectual
              Property Rights or other rights of a third party.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                11.
                Term and Termination
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              11.1.
              This Agreement shall commence on the Effective Date and shall continue for an
              initial term of [Specify Term, e.g., one (1) year] ("Initial Term").
              Thereafter, this Agreement shall automatically renew for successive [Specify
              Renewal Term, e.g., one (1) year] periods (each a "Renewal Term"), unless
              either Party gives the other Party written notice of non-renewal at least
              [Specify Notice Period, e.g., thirty (30)] days prior to the end of the
              then-current term. <br />
              11.2. Either Party may terminate this Agreement: * For
              convenience, with [Specify Notice Period, e.g., sixty (60)] days prior written
              notice to the other Party. * Immediately upon written notice if the other Party
              commits a material breach of this Agreement and fails to cure such breach
              within [Specify Cure Period, e.g., thirty (30)] days of receiving written
              notice thereof. * Immediately if the other Party becomes insolvent, makes an
              assignment for the benefit of creditors, or files for bankruptcy. 11.3. <br />
              The
              Dataspace Provider may suspend or terminate the Data Consumer's access to the
              Dataspace or specific Data immediately if the Data Consumer violates any
              critical provisions of this Agreement or Dataspace Policies, particularly those
              related to data security, confidentiality, or use restrictions. <br />
              11.4. <b>
                Effect
                of Termination:
              </b> Upon termination or expiration of this Agreement: * The
              Data Consumer's right to access and use the Data shall immediately cease. * The
              Data Consumer shall promptly delete or destroy all Data received under this
              Agreement from its systems and records and certify such deletion/destruction in
              writing to the Dataspace Provider upon request. This obligation does not extend
              to derivative works that do not contain or reveal the original Data in a
              disaggregated or identifiable form, provided their creation and retention are
              compliant with this Agreement. * Provisions that by their nature are intended
              to survive termination (including but not limited to Confidentiality,
              Intellectual Property Rights, Liability and Indemnification, Governing Law)
              shall survive.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                12.
                Audit Rights
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              12.1.
              The Dataspace Provider or its designated representative shall have the right,
              upon reasonable prior written notice and during normal business hours, to audit
              the Data Consumer's compliance with the terms of this Agreement, particularly
              with respect to data security and use restrictions. The Data Consumer agrees to
              cooperate fully with any such audit. The costs of such audit shall be borne by
              the Dataspace Provider, unless the audit reveals a material breach by the Data
              Consumer, in which case the Data Consumer shall reimburse the Dataspace
              Provider for the reasonable costs of the audit.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                13.
                Notices
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              13.1.
              All notices, requests, consents, claims, demands, waivers, and other
              communications hereunder shall be in writing and addressed to the Parties at
              the addresses set forth on the first page of this Agreement (or to such other
              address that may be designated by the receiving Party from time to time in
              accordance with this section). Notices shall be deemed effectively given: (a)
              when received, if delivered by hand, with signed confirmation of receipt; (b)
              when received, if sent by a nationally recognized overnight courier, signature
              required; (c) on the date sent by facsimile or email (with confirmation of
              transmission), if sent during normal business hours of the recipient, and on
              the next business day, if sent after normal business hours of the recipient; or
              (d) on the [e.g., third] day after the date mailed, by certified or registered
              mail, return receipt requested, postage prepaid.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                14.
                Entire Agreement and Amendments
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              14.1.
              This Agreement, including all Annexes and incorporated Dataspace Policies,
              constitutes the entire agreement between the Parties with respect to the
              subject matter hereof and supersedes all prior and contemporaneous
              understandings, agreements, representations, and warranties, both written and
              oral. <br />
              14.2. No amendment to or modification of this Agreement shall be
              effective unless it is in writing and signed by an authorized representative of
              each Party.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                15.
                Severability
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              15.1.
              If any term or provision of this Agreement is found by a court of competent
              jurisdiction to be invalid, illegal, or unenforceable, such invalidity,
              illegality, or unenforceability shall not affect any other term or provision of
              this Agreement or invalidate or render unenforceable such term or provision in
              any other jurisdiction.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                16.
                Waiver
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              16.1.
              No waiver by either Party of any of the provisions hereof shall be effective
              unless explicitly set forth in writing and signed by the Party so waiving. No
              failure to exercise, or delay in exercising, any rights, remedy, power, or
              privilege arising from this Agreement shall operate or be construed as a waiver
              thereof.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                17.
                Assignment
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              17.1.
              The Data Consumer shall not assign or transfer any of its rights or delegate
              any of its obligations under this Agreement without the prior written consent
              of the Dataspace Provider. Any purported assignment or delegation in violation
              of this Section shall be null and void.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                18.
                Governing Law and Dispute Resolution
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              18.1.
              This Agreement shall be governed by and construed in accordance with the laws
              of [Jurisdiction, e.g., the country/state where the Dataspace Provider is
              established], without regard to its conflict of laws principles. <br />
              18.2. Any
              dispute, controversy, or claim arising out of or relating to this Agreement, or
              the breach, termination, or invalidity thereof, shall be settled by [Choose
              one: e.g., arbitration in accordance with the rules of [Arbitration
              Institution] in [City, Country] / litigation in the competent courts of [City,
              Country]].
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                19.
                Force Majeure
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              19.1.
              Neither Party shall be liable or responsible to the other Party, nor be deemed
              to have defaulted under or breached this Agreement, for any failure or delay in
              fulfilling or performing any term of this Agreement (except for any obligations
              to make payments), when and to the extent such failure or delay is caused by or
              results from acts beyond the impacted Party's ("Impacted Party") reasonable
              control, including, without limitation, the following force majeure events
              ("Force Majeure Event(s)"): (a) acts of God; (b) flood, fire, earthquake, or
              explosion; (c) war, invasion, hostilities (whether war is declared or not),
              terrorist threats or acts, riot, or other civil unrest; (d) government order,
              law, or actions; (e) embargoes or blockades in effect on or after the date of
              this Agreement; (f) national or regional emergency; (g) strikes, labor
              stoppages or slowdowns, or other industrial disturbances; and (h)
              telecommunication breakdowns, power outages or shortages, or other similar
              events. The Impacted Party shall give notice within [e.g., ten (10)] days of
              the Force Majeure Event to the other Party, stating the period of time the
              occurrence is expected to continue.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                IN
                WITNESS WHEREOF,
              </b> the Parties hereto have executed this Data Consumer
              Agreement as of the Effective Date.
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                DATASPACE
                PROVIDER:
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              [Dataspace
              Provider Name]
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              By:
              _________________________ Name: [Authorized Signatory Name] Title: [Authorized Signatory
              Title] Date: _________________________
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                DATA CONSUMER:
              </b>
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              [Data Consumer Company Name]
            </span>
          </p>

          <p class=MsoBodyText>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              By:
              _________________________ Name: [Authorized Signatory Name] Title: [Authorized
              Signatory Title] Date: _________________________
            </span>
          </p>

          <div class=MsoNormal align=center style='text-align:center'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
            </span>
            <hr size=2 width="100%" align=center />
          </div>

          <p class=FirstParagraph>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                Annex A: Data Specification
              </b>
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo3'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>Description of Data to be Accessed:</b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo4'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [Dataset 1 Name/ID]: [Brief description, source
              (if disclosable), type (e.g., sensor data, market prices, weather data),
              format, granularity, frequency of updates, specific fields included/excluded]
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo4'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [Dataset 2 Name/ID]: [Details as above]
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo3'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>
                Specific Usage Restrictions for Data (if any,
                beyond main agreement):
              </b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo5'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [Dataset 1]: [e.g., "For internal research only,
              not for direct inclusion in publicly distributed reports."]
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo3'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>
                Data Retention Period by Consumer (if
                different from main agreement):
              </b>
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo3'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>
                Anonymization/Pseudonymization Standards
                Applied (if applicable):
              </b>
            </span>
          </p>

          <div class=MsoNormal align=center style='text-align:center'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
            </span>
            <hr size=2 width="100%" align="center" />
          </div>

          <p class=FirstParagraph>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <b>
                Annex
                B: Fees and Payment Terms (If Applicable)
              </b>
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo6'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>Access Fees:</b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo7'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [Details of subscription fees, per-dataset fees,
              per-API call fees, etc.]
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo6'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>Payment Schedule:</b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo8'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [e.g., Monthly, Quarterly, Annually in advance]
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo6'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>Payment Methods:</b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo9'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [e.g., Bank transfer, Credit card]
            </span>
          </p>

          <p class=Compact style='margin-left:36.0pt;text-indent:-24.0pt;mso-list:l1 level1 lfo6'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  *<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> <b>Late Payment Penalties:</b>
            </span>
          </p>

          <p class=Compact style='margin-left:72.0pt;text-indent:-24.0pt;mso-list:l1 level2 lfo10'>
            <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'>
              <span style='mso-bidi-font-family:Cambria;mso-bidi-theme-font:minor-latin'>
                <span style='mso-list:Ignore'>
                  -<span style='font:7.0pt "Times New Roman"'>
                    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
                  </span>
                </span>
              </span> [e.g., Interest rate on overdue amounts]
            </span>
          </p>

          <span style='mso-bookmark:X6578c2d1a5b878a735036df34dfae3863bebc47'></span>

          <p class=FirstParagraph></p>

        </div>
        <button @click="fnClose" class="action-btn fit-content">Close</button>
      </div>
    </div>
  </div>
</template>

<script>
  /*
  {
    "status": "REQUESTED",
      "resolvedAt": null,
        "request": {
      "dataspaceId": "67d35bc21076a8a366257b63",
        "username": "dsa1",
          "requestDate": "2025-05-05T16:25:01.046000",
            "dataspace": {
        "name": "Dataspace A",
          "did": "did:web:dsa",
            "responsible": {
          "name": "Jhon Doh",
            "email": "jhon@doh.com"
        },
        "properties": {
          "description": "This is a test for DS2 data space A",
            "website": "website.com"
        },
        "updatedAt": "2025-04-28T18:28:02.941000",
          "collaborationList": [],
            "id": "67d35bc21076a8a366257b63"
      }
    },
    "approve": {
      "dataspaceId": "6818e627f57b6626b2ccfff2",
        "username": null,
          "decisionDate": null,
            "dataspace": {
        "responsible": {
          "name": "test321 Hello123",
            "email": "test@mail.com"
        },
        "name": "ds2",
          "properties": {
          "description": "Description",
            "website": "www.ds2.com",
              "industrialSector": "Computer"
        },
        "did": "did:web:www.ds2.com",
          "updatedBy": "test",
            "updatedAt": "2025-05-05T16:40:40.890000",
              "createdAt": "2025-05-05T16:24:07.772000",
                "createdBy": "test",
                  "id": "6818e627f57b6626b2ccfff2"
      }
    },
    "createdAt": "2025-05-05T16:25:01.046000",
      "createdBy": "dsa1",
        "updatedAt": "2025-05-05T16:25:01.046000",
          "updatedBy": "dsa1",
            "id": "6818e65df57b6626b2ccffff"
  }
  */
  import { formatDateToLocale } from '@/utils/Utils';

  export default {
    name: "PolicyAgreementComponent",
    emits: ["onError", "onClose", "onSave"],
    components: {

    },
    props: {
      dataspaceAgreement: Object,
      isOpen: Boolean,
      currentUser: Object
    },
    data() {
      return {
        visible: false,
        entity: {
          collaboration: {
            request: { dataspace: { name: undefined } },
            approve: { dataspace: { name: undefined } }
          },
        }
      }
    },
    created() {
      console.log("Policy Agreement Component: Created");
    },
    watch: {
      isOpen: function (val) {
        console.log("watch - isOpen - val: ", val);
        if (val == true) {
          this.entity = this.dataspaceAgreement;
        }
        this.visible = val;
      },
      dataspace: function (val) {
        this.entity = val;
      }
    },
    methods: {
      fnClose() {
        this.$emit('onClose');
      },
      fnFormatDate(timestamp) {
        return formatDateToLocale(timestamp);
      },
    }
  };
</script>
<style scoped>
  .description {
    color: #666;
    line-height: 1.6;
    margin-bottom: 1.5rem;
  }

  .modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0,0,0,0.5);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1000;
  }

  .modal-content {
    background: white;
    /*width: 90%;*/
    height: 80%;
    max-width: 1024px;
    border-radius: 12px;
    padding: 2rem;
    position: relative;
    overflow-y: auto;
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
  }

    .modal-header h3 {
      color: var(--primary-color);
      margin: 0;
      font-size: 2rem;
    }

  .close-btn {
    background: none;
    border: none;
    font-size: 1.5rem;
    cursor: pointer;
    color: #666;
    padding: 0 0.5rem;
  }

    .close-btn:hover {
      color: var(--primary-color);
    }

  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
    margin-bottom: 2rem;
  }

  .form-group {
    margin-bottom: 0.5rem;
  }

  .form-label {
    display: block;
    margin-bottom: 0.5rem;
    color: var(--accent-color);
    font-weight: 500;
  }

  .form-input {
    width: 100%;
    padding: 0.8rem;
    border: 2px solid #e0e0e0;
    border-radius: 6px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
  }

    .form-input:focus {
      outline: none;
      border-color: var(--secondary-color);
      box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.1);
    }

  .submit-btn {
    width: 100%;
    padding: 1rem;
    background: var(--secondary-color);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 1.1rem;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.2s ease, background 0.3s ease;
  }

    .submit-btn:hover {
      background: #3aa876;
      transform: translateY(-1px);
    }

  .max-width-800 {
    max-width: 800px;
  }
  /* Font Definitions */
  @font-face {
    font-family: "Cambria Math";
    panose-1: 2 4 5 3 5 4 6 3 2 4;
    mso-font-charset: 0;
    mso-generic-font-family: roman;
    mso-font-pitch: variable;
    mso-font-signature: -536869121 1107305727 33554432 0 415 0;
  }

  @font-face {
    font-family: Calibri;
    panose-1: 2 15 5 2 2 2 4 3 2 4;
    mso-font-charset: 0;
    mso-generic-font-family: swiss;
    mso-font-pitch: variable;
    mso-font-signature: -469750017 -1040178053 9 0 511 0;
  }

  @font-face {
    font-family: Cambria;
    panose-1: 2 4 5 3 5 4 6 3 2 4;
    mso-font-charset: 0;
    mso-generic-font-family: roman;
    mso-font-pitch: variable;
    mso-font-signature: -536869121 1107305727 33554432 0 415 0;
  }

  @font-face {
    font-family: Consolas;
    panose-1: 2 11 6 9 2 2 4 3 2 4;
    mso-font-charset: 0;
    mso-generic-font-family: roman;
    mso-font-pitch: auto;
    mso-font-signature: 0 0 0 0 0 0;
  }
  /* Style Definitions */
  p.MsoNormal, li.MsoNormal, div.MsoNormal {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: "";
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  h1 {
    mso-style-priority: 9;
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 24.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 1;
    font-size: 16.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
    mso-font-kerning: 0pt;
  }

  h2 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 2;
    font-size: 14.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  h3 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 3;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  h4 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 4;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
    font-weight: normal;
    mso-bidi-font-weight: bold;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  h5 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 5;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
    font-weight: normal;
    mso-bidi-font-style: italic;
  }

  h6 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 6;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
    font-weight: normal;
  }

  p.MsoHeading7, li.MsoHeading7, div.MsoHeading7 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 7;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  p.MsoHeading8, li.MsoHeading8, div.MsoHeading8 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 8;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  p.MsoHeading9, li.MsoHeading9, div.MsoHeading9 {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 10.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    mso-outline-level: 9;
    font-size: 12.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  p.MsoFootnoteText, li.MsoFootnoteText, div.MsoFootnoteText {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.MsoCaption, li.MsoCaption, div.MsoCaption {
    mso-style-unhide: no;
    mso-style-link: "Caption Char";
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 6.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.MsoFootnoteReference {
    mso-style-unhide: no;
    mso-style-parent: "Caption Char";
    vertical-align: super;
  }

  p.MsoTitle, li.MsoTitle, div.MsoTitle {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 24.0pt;
    margin-right: 0cm;
    margin-bottom: 12.0pt;
    margin-left: 0cm;
    text-align: center;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 18.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #345A8A;
    mso-themecolor: accent1;
    mso-themeshade: 181;
    font-weight: bold;
  }

  p.MsoBodyText, li.MsoBodyText, div.MsoBodyText {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    margin-top: 9.0pt;
    margin-right: 0cm;
    margin-bottom: 9.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.MsoSubtitle, li.MsoSubtitle, div.MsoSubtitle {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: Title;
    mso-style-next: "Body Text";
    margin-top: 12.0pt;
    margin-right: 0cm;
    margin-bottom: 12.0pt;
    margin-left: 0cm;
    text-align: center;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 15.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #345A8A;
    mso-themecolor: accent1;
    mso-themeshade: 181;
    font-weight: bold;
  }

  p.MsoDate, li.MsoDate, div.MsoDate {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: "";
    mso-style-next: "Body Text";
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    text-align: center;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.MsoBlockText, li.MsoBlockText, div.MsoBlockText {
    mso-style-priority: 9;
    mso-style-qformat: yes;
    mso-style-parent: "Body Text";
    mso-style-next: "Body Text";
    margin-top: 5.0pt;
    margin-right: 24.0pt;
    margin-bottom: 5.0pt;
    margin-left: 24.0pt;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  a:link, span.MsoHyperlink {
    mso-style-unhide: no;
    mso-style-parent: "Caption Char";
    color: #4F81BD;
    mso-themecolor: accent1;
  }

  a:visited, span.MsoHyperlinkFollowed {
    mso-style-unhide: no;
    color: purple;
    mso-themecolor: followedhyperlink;
    text-decoration: underline;
    text-underline: single;
  }

  p.MsoBibliography, li.MsoBibliography, div.MsoBibliography {
    mso-style-unhide: no;
    mso-style-qformat: yes;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.MsoTocHeading, li.MsoTocHeading, div.MsoTocHeading {
    mso-style-priority: 39;
    mso-style-qformat: yes;
    mso-style-parent: "Heading 1";
    mso-style-next: "Body Text";
    margin-top: 12.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    line-height: 107%;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 16.0pt;
    font-family: "Calibri",sans-serif;
    mso-ascii-font-family: Calibri;
    mso-ascii-theme-font: major-latin;
    mso-fareast-font-family: "Times New Roman";
    mso-fareast-theme-font: major-fareast;
    mso-hansi-font-family: Calibri;
    mso-hansi-theme-font: major-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: major-bidi;
    color: #365F91;
    mso-themecolor: accent1;
    mso-themeshade: 191;
  }

  p.FirstParagraph, li.FirstParagraph, div.FirstParagraph {
    mso-style-name: "First Paragraph";
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: "Body Text";
    mso-style-next: "Body Text";
    margin-top: 9.0pt;
    margin-right: 0cm;
    margin-bottom: 9.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.Compact, li.Compact, div.Compact {
    mso-style-name: Compact;
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: "Body Text";
    margin-top: 1.8pt;
    margin-right: 0cm;
    margin-bottom: 1.8pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.Author, li.Author, div.Author {
    mso-style-name: Author;
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-parent: "";
    mso-style-next: "Body Text";
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    text-align: center;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.AbstractTitle, li.AbstractTitle, div.AbstractTitle {
    mso-style-name: "Abstract Title";
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-next: Abstract;
    margin-top: 15.0pt;
    margin-right: 0cm;
    margin-bottom: 0cm;
    margin-left: 0cm;
    text-align: center;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 10.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    color: #345A8A;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  p.Abstract, li.Abstract, div.Abstract {
    mso-style-name: Abstract;
    mso-style-unhide: no;
    mso-style-qformat: yes;
    mso-style-next: "Body Text";
    margin-top: 5.0pt;
    margin-right: 0cm;
    margin-bottom: 15.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 10.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.DefinitionTerm, li.DefinitionTerm, div.DefinitionTerm {
    mso-style-name: "Definition Term";
    mso-style-unhide: no;
    mso-style-next: Definition;
    margin: 0cm;
    mso-pagination: widow-orphan lines-together;
    page-break-after: avoid;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  p.Definition, li.Definition, div.Definition {
    mso-style-name: Definition;
    mso-style-unhide: no;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.TableCaption, li.TableCaption, div.TableCaption {
    mso-style-name: "Table Caption";
    mso-style-unhide: no;
    mso-style-parent: Caption;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 6.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    page-break-after: avoid;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  p.ImageCaption, li.ImageCaption, div.ImageCaption {
    mso-style-name: "Image Caption";
    mso-style-unhide: no;
    mso-style-parent: Caption;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 6.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  p.Figure, li.Figure, div.Figure {
    mso-style-name: Figure;
    mso-style-unhide: no;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  p.CaptionedFigure, li.CaptionedFigure, div.CaptionedFigure {
    mso-style-name: "Captioned Figure";
    mso-style-unhide: no;
    mso-style-parent: Figure;
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    page-break-after: avoid;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  span.CaptionChar {
    mso-style-name: "Caption Char";
    mso-style-unhide: no;
    mso-style-locked: yes;
    mso-style-link: Caption;
  }

  span.VerbatimChar {
    mso-style-name: "Verbatim Char";
    mso-style-unhide: no;
    mso-style-locked: yes;
    mso-style-parent: "Caption Char";
    mso-style-link: "Source Code";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
  }

  span.SectionNumber {
    mso-style-name: "Section Number";
    mso-style-unhide: no;
    mso-style-parent: "Caption Char";
  }

  p.SourceCode, li.SourceCode, div.SourceCode {
    mso-style-name: "Source Code";
    mso-style-unhide: no;
    mso-style-link: "Verbatim Char";
    margin-top: 0cm;
    margin-right: 0cm;
    margin-bottom: 10.0pt;
    margin-left: 0cm;
    mso-pagination: widow-orphan;
    word-break: break-all;
    font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
  }

  span.KeywordTok {
    mso-style-name: KeywordTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #007020;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  span.DataTypeTok {
    mso-style-name: DataTypeTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #902000;
  }

  span.DecValTok {
    mso-style-name: DecValTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #40A070;
  }

  span.BaseNTok {
    mso-style-name: BaseNTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #40A070;
  }

  span.FloatTok {
    mso-style-name: FloatTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #40A070;
  }

  span.ConstantTok {
    mso-style-name: ConstantTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #880000;
  }

  span.CharTok {
    mso-style-name: CharTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #4070A0;
  }

  span.SpecialCharTok {
    mso-style-name: SpecialCharTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #4070A0;
  }

  span.StringTok {
    mso-style-name: StringTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #4070A0;
  }

  span.VerbatimStringTok {
    mso-style-name: VerbatimStringTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #4070A0;
  }

  span.SpecialStringTok {
    mso-style-name: SpecialStringTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #BB6688;
  }

  span.ImportTok {
    mso-style-name: ImportTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: green;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  span.CommentTok {
    mso-style-name: CommentTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #60A0B0;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.DocumentationTok {
    mso-style-name: DocumentationTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #BA2121;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.AnnotationTok {
    mso-style-name: AnnotationTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #60A0B0;
    font-weight: bold;
    mso-bidi-font-weight: normal;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.CommentVarTok {
    mso-style-name: CommentVarTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #60A0B0;
    font-weight: bold;
    mso-bidi-font-weight: normal;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.OtherTok {
    mso-style-name: OtherTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #007020;
  }

  span.FunctionTok {
    mso-style-name: FunctionTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #06287E;
  }

  span.VariableTok {
    mso-style-name: VariableTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #19177C;
  }

  span.ControlFlowTok {
    mso-style-name: ControlFlowTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #007020;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  span.OperatorTok {
    mso-style-name: OperatorTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #666666;
  }

  span.BuiltInTok {
    mso-style-name: BuiltInTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: green;
  }

  span.ExtensionTok {
    mso-style-name: ExtensionTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
  }

  span.PreprocessorTok {
    mso-style-name: PreprocessorTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #BC7A00;
  }

  span.AttributeTok {
    mso-style-name: AttributeTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #7D9029;
  }

  span.RegionMarkerTok {
    mso-style-name: RegionMarkerTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
  }

  span.InformationTok {
    mso-style-name: InformationTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #60A0B0;
    font-weight: bold;
    mso-bidi-font-weight: normal;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.WarningTok {
    mso-style-name: WarningTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: #60A0B0;
    font-weight: bold;
    mso-bidi-font-weight: normal;
    font-style: italic;
    mso-bidi-font-style: normal;
  }

  span.AlertTok {
    mso-style-name: AlertTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: red;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  span.ErrorTok {
    mso-style-name: ErrorTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
    color: red;
    font-weight: bold;
    mso-bidi-font-weight: normal;
  }

  span.NormalTok {
    mso-style-name: NormalTok;
    mso-style-unhide: no;
    mso-style-parent: "Verbatim Char";
    mso-ansi-font-size: 11.0pt;
    font-family: "Consolas",serif;
    mso-ascii-font-family: Consolas;
    mso-hansi-font-family: Consolas;
  }

  .MsoChpDefault {
    mso-style-type: export-only;
    mso-default-props: yes;
    font-size: 12.0pt;
    mso-ansi-font-size: 12.0pt;
    mso-bidi-font-size: 12.0pt;
    font-family: "Cambria",serif;
    mso-ascii-font-family: Cambria;
    mso-ascii-theme-font: minor-latin;
    mso-fareast-font-family: Cambria;
    mso-fareast-theme-font: minor-latin;
    mso-hansi-font-family: Cambria;
    mso-hansi-theme-font: minor-latin;
    mso-bidi-font-family: "Times New Roman";
    mso-bidi-theme-font: minor-bidi;
    mso-font-kerning: 0pt;
    mso-ligatures: none;
  }

  .MsoPapDefault {
    mso-style-type: export-only;
    margin-bottom: 10.0pt;
  }

  @page WordSection1 {
    size: 612.0pt 792.0pt;
    margin: 70.85pt 3.0cm 70.85pt 3.0cm;
    mso-header-margin: 36.0pt;
    mso-footer-margin: 36.0pt;
    mso-paper-source: 0;
  }

  div.WordSection1 {
    page: WordSection1;
  }
  /* List Definitions */
  @list l0 {
    mso-list-id: 43408;
    mso-list-template-ids: -1839196094;
  }

  @list l0:level1 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level2 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level3 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level4 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level5 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level6 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level7 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level8 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l0:level9 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: " ";
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1 {
    mso-list-id: 43409;
    mso-list-template-ids: 1400404020;
  }

  @list l1:level1 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: •;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level2 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: –;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level3 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: •;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level4 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: –;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level5 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: •;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level6 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: –;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level7 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: •;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level8 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: –;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  @list l1:level9 {
    mso-level-start-at: 0;
    mso-level-number-format: bullet;
    mso-level-text: •;
    mso-level-tab-stop: none;
    mso-level-number-position: left;
    text-indent: -24.0pt;
  }

  ol {
    margin-bottom: 0cm;
  }

  ul {
    margin-bottom: 0cm;
  }
 
</style>
