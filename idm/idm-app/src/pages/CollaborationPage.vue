<template>
  <div class="collaboration-container">

    <div class="collaboration-section">
      <h2 class="section-title">My dataspaces</h2>
      <loading-component v-if="loading.myDataspaces" size="big" :show="loading.myDataspaces"></loading-component>
      <template v-else>
        <ul v-if="myDataspaces.length > 0" class="dataspace-list">
          
          <li v-for="dataspace in myDataspaces" :key="dataspace.id"
              @click="fnShowMyDataspace(dataspace)" class="dataspace-card">
            <div class="card-header">
              <h3 class="dataspace-name">{{ dataspace.name }}</h3>
            </div>
            <p class="ds2-id">{{ fnGetSelectProperty(dataspace, 'industrialSector') }}</p> <!-- Get Industrial Sector -->
            <p class="dataspace-did">{{ fnGetTags(dataspace, 3) }}</p>
            <p class="dataspace-did">👥 {{ dataspace.members }} Members.  </p>
          </li>
          <li v-if="!currentUser['authority']" class="button-card">
            <button @click="fnLinkToDataspace" class="action-btn fit-content margin-left-1rem">
              Link to a Dataspace
            </button>
          </li>
        </ul>
        <div v-else class="empty-state">
          <p>No dataspaces found. Register a dataspace first!</p>
          <br />
          <button @click="fnRegisterDataspace" class="action-btn fit-content">
            Register Dataspace
          </button>
          <button @click="fnLinkToDataspace" class="action-btn fit-content margin-left-1rem">
            Link to a Dataspace
          </button>
        </div>
      </template>
    </div>

    <template v-if="currentUser.authority">
      <!-- Collaboration requested -->
      <div class="collaboration-section">
        <div class="section-header" @click="expandRequest = !expandRequest">
          <h2 class="section-title">Collaboration requested</h2>
          <div v-if="requestList.length > 0" class="section-state toggle-icon">{{ expandRequest ? '▲' : '▼' }}</div>
        </div>
        <loading-component v-if="loading.requested" size="big" :show="loading.requested"></loading-component>
        <template v-else>
          <div v-if="requestList.length === 0" class="empty-state">
            <p>No Collaboration Requested found.</p>
          </div>
          <div v-if="expandRequest && requestList.length > 0" class="section-list">
            <ul class="dataspace-list">
              <li v-for="dataspace in requestList"
                  :key="dataspace.id"
                  class="dataspace-card"
                  @click="fnSelectRequest(dataspace)">
                <div class="card-header">
                  <h3 class="dataspace-name">{{ dataspace.name }}</h3>
                </div>
                <p class="dataspace-did"><span class="bold">Status:</span> REQUESTED</p>
                <template v-if="dataspace['accessLevel'] > 2">
                  <p class="ds2-id">{{ fnGetSelectProperty(dataspace, 'industrialSector') }}</p> <!-- Get Industrial Sector -->
                  <p class="dataspace-did">{{ fnGetTags(dataspace, 3) }}</p>
                  <p class="dataspace-did">👥 {{ dataspace.members }} Members.</p>
                </template>
              </li>
            </ul>
          </div>
        </template>
      </div>

      <!-- Collaboration Approved -->
      <div class="collaboration-section">
        <div class="section-header" @click="expandApproved = !expandApproved">
          <h2 class="section-title">Collaboration Approved</h2>
          <div v-if="collaborationList.length > 0" class="section-state toggle-icon">{{ expandApproved ? '▲' : '▼' }}</div>
        </div>
        <loading-component v-if="loading.approved" size="big" :show="loading.approved"></loading-component>
        <template v-else>
          <div v-if="collaborationList.length === 0" class="empty-state">
            <p>No Collaboration Approved found.</p>
          </div>
          <div v-if="expandApproved && collaborationList.length > 0" class="section-list">
            <ul class="dataspace-list">
              <dataspace-card-component v-for="dataspace in collaborationList"
                                        :key="dataspace.id" :dataspace="dataspace"
                                        @onOpen="fnSelectCollaboration"></dataspace-card-component>
              <!--<li v-for="dataspace in collaborationList"
                  :key="dataspace.id"
                  class="dataspace-card"
                  @click="fnSelectCollaboration(dataspace)">
                <div class="card-header">
                  <h3 class="dataspace-name">{{ dataspace.name }}</h3>
                </div>
                <p class="ds2-id">{{ fnGetSelectProperty(dataspace, 'industrialSector') }}</p> 
                <p class="dataspace-did">{{ fnGetTags(dataspace, 3) }}</p>
                <p class="dataspace-did">👥 {{ dataspace.members }} Members.</p>
              </li>-->
            </ul>
          </div>
        </template>
      </div>

      <!-- Available Dataspaces -->
      <div class="collaboration-section">
        <div class="section-header">
          <h2 class="section-title">Available dataspaces in DS2</h2>
          <div class="search-wrapper">
            <input type="text"
                   v-model="searchTerm"
                   placeholder="Quick Search..."
                   class="search-input"
                   @input="fnQuickSearch" />
            <span class="search-icon">🔍</span>
            <!--<div v-if="quickSearchLoading" class="loader"></div>-->
          </div>
          <button @click.prevent="fnSearchOpen" class="action-btn fit-content margin-left-1rem">
            Advanced Search
          </button>
          <div v-if="dataspaces.length > 0" @click="expandAvailable = !expandAvailable" class="section-state toggle-icon">{{ expandAvailable ? '▲' : '▼' }}</div>
        </div>
        <div v-if="showSearchBar" class="search-container">
          <span class="search-title bold">Search parameters: </span>
          <span v-if="fnStringHasValue(search.name)" class="search-parameter">
            <span class="bold in-line">Dataspace Name: </span>
            <span class="in-line">{{ search.name }}</span>
            <button class="delete" @click="fnDeleteParameter('search-name')">x</button>
          </span>
          <span v-if="fnStringHasValue(search.description)" class="search-parameter">
            <span class="bold in-line">Dataspace Description: </span>
            <span class="in-line">{{ search.description }}</span>
            <button class="delete" @click="fnDeleteParameter('search-description')">x</button>
          </span>
          <span v-if="fnArrayHasValue(search.industrialSector)" class="search-parameter">
            <span class="bold in-line"> Industrial Sector: </span>
            <span class="in-line">{{ fnTagText(search.industrialSector) }}</span>
            <button class="delete" @click="fnDeleteParameter('search-industrial')">x</button>
          </span>
          <span v-if="fnArrayHasValue(search.tags)" class="search-parameter">
            <span class="bold in-line">Tags: </span>
            <span class="in-line">{{ fnTagText(search.tags) }}</span>
            <button class="delete" @click="fnDeleteParameter('search-tags')">x</button>
          </span>
          <span class="search-clear" @click="fnClearFilters">Clear filters</span>
        </div>
        <loading-component v-if="loading.available" size="big" :show="loading.available"></loading-component>
        <template v-else>
          <div v-if="dataspaces.length === 0" class="empty-state">
            <p>No dataspaces found. Register a dataspace first!</p>
          </div>
          <div v-if="expandAvailable && dataspaces.length > 0" class="section-list">
            <ul class="dataspace-list">
              <li v-for="dataspace in filteredDataspaces"
                  :key="dataspace.id"
                  class="dataspace-card"
                  @click="fnSelectDataspace(dataspace)">
                <!--@click="selectDataspace(dataspace)"-->
                <div class="card-header">
                  <h3 class="dataspace-name">{{ dataspace.name }}</h3>
                </div>
                <template v-if="dataspace['accessLevel'] > 2">
                  <p class="ds2-id">{{ fnGetSelectProperty(dataspace, 'industrialSector') }}</p> <!-- Get Industrial Sector -->
                  <p class="dataspace-did">{{ fnGetTags(dataspace, 3) }}</p>
                  <p class="dataspace-did">👥 {{ dataspace.members }} Members.  </p>
                </template>
              </li>
            </ul>
          </div>
        </template>
      </div>

    </template>
  </div>
  <!-- Available Dataspace -->
  <div v-if="showSelected" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>{{ selectedDataspace["name"] }}</h3>
        <button @click="showSelected = false" class="close-btn">&times;</button>
      </div>
      <loading-component v-if="loading.dataspace" size="big" :show="loading.dataspace" />
      <template v-else>
        <div class="responsible-info" v-if="selectedDataspace['accessLevel'] > 1">
          <h4>Responsible Contact</h4>
          <p>👤 {{ selectedDataspace.responsible.name }}</p>
          <p>📧 {{ selectedDataspace.responsible.email }}</p>
        </div>
        <div class="modal-body" v-if="selectedDataspace['accessLevel'] > 2">
          <p class="description">
            <span class="bold">DID:</span> {{ selectedDataspace.did }}
          </p>
          <div v-if="loading.customProperties" class="responsible-info">
            <loading-component size="medium" :show="loading.customProperties" />
          </div>
          <template v-else>
            <p v-for="(property, index) in selectedDataspace.customProperties" :key="index"
               class="description">
              <span v-if="property.htmlControl == 'textarea'"><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
              <span v-else-if="property.htmlControl == 'select'"><span class="bold">{{ property.text }}:</span> {{ fnSelectText(property.value) }}</span>
              <span v-else-if="property.htmlControl == 'tag-control'"><span class="bold">{{ property.text}}:</span> {{ fnTagText(property.value) }}</span>
              <span v-else><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
            </p>
          </template>
          <members-table-component :dataspaceId="selectedDataspace.id" @onError="fnShowToast"></members-table-component>
          <div v-if="loading.documents" class="responsible-info">
            <loading-component size="medium" :show="loading.documents"></loading-component>
          </div>
          <template v-else>
            <div v-if="fnArrayHasValue(selectedDataspace['documents'])" class="responsible-info">
              <file-table-component v-model="selectedDataspace.documents" :hideDelete="true" :showTitle="true"
                                    :dataspaceId="selectedDataspace.id" :hideColumns="true"
                                    @onDownload="fnShowToast" @onDelete="fnShowToast" @onError="fnShowToast" />
            </div>
          </template>
        </div>
        <button @click="fnRequestCollaboration(selectedDataspace)" class="action-btn">
          Request Collaboration
        </button>
      </template>
    </div>
  </div>

  <!-- Requested Collaboration-->
  <div v-if="showRequest" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Collaboration Request</h3>
        <button @click="showRequest = false" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <loading-component v-if="loading.dataspace" size="big" :show="loading.dataspace"></loading-component>
        <template v-else>
          <p class="description">
            <span class="bold">Status:</span> {{ selectedRequest.status }}
          </p>
          <div v-if="selectedRequest.approve.dataspaceId !== currentUser['dataspaceId']" class="responsible-info">
            <h4>Requested to:</h4>
            <p>♻️ {{ selectedRequest.approve.dataspace.name }}</p>
          </div>
          <div v-else class="responsible-info">
            <h4>Requested by</h4>
            <p>♻️ {{ selectedRequest.request.dataspace.name }}</p> <!--👥-->
            <p>📅 {{ new Date(selectedRequest.request.requestDate).toLocaleDateString() }}</p>
          </div>
          <div v-if="selectedRequest.dataspace['accessLevel'] > 1" class="responsible-info">
            <h4>Responsible Contact</h4>
            <p>👤 {{ selectedRequest.dataspace.responsible.name }}</p>
            <p>📧 {{ selectedRequest.dataspace.responsible.email }}</p>
          </div>
          <template v-if="selectedRequest.dataspace['accessLevel'] > 2">
            <p class="description">
              <span class="bold">DID:</span> {{ selectedRequest.dataspace.did }}
            </p>
            <div v-if="loading.customProperties" class="responsible-info">
              <loading-component size="medium" :show="loading.customProperties"></loading-component>
            </div>
            <template v-else>
              <p v-for="(property, index) in selectedRequest.dataspace.customProperties" :key="index"
                 class="description">
                <span v-if="property.htmlControl == 'textarea'"><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
                <span v-else-if="property.htmlControl == 'select'"><span class="bold">{{ property.text }}:</span> {{ fnSelectText(property.value) }}</span>
                <span v-else-if="property.htmlControl == 'tag-control'"><span class="bold">{{ property.text}}:</span> {{ fnTagText(property.value) }}</span>
                <span v-else><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
              </p>
            </template>
            <members-table-component :dataspaceId="selectedRequest.dataspace.id" @onError="fnShowToast"></members-table-component>
            <div v-if="loading.documents" class="responsible-info">
              <loading-component size="medium" :show="loading.documents"></loading-component>
            </div>
            <template v-else>
              <div v-if="fnArrayHasValue(selectedRequest['documents'])" class="responsible-info">
                <file-table-component v-model="selectedRequest.documents" :hideDelete="true" :showTitle="true"
                                      :dataspaceId="selectedRequest.dataspace.id" :hideColumns="true"
                                      @onDownload="fnShowToast" @onDelete="fnShowToast" @onError="fnShowToast" />
              </div>
            </template>
          </template>
          <div class="responsible-info">
            <button @click="fnOpenPolicyAgreement(selectedRequest)" class="action-btn secondary-btn-color half">Policy Agreement</button>
          </div>
          <template v-if="selectedRequest.approve.dataspaceId === currentUser['dataspaceId']">
            <button @click="fnApproveCollaboration(selectedRequest)" class="action-btn half">Approve</button>
            <button @click="fnRejectCollaboration(selectedRequest)" class="action-btn half error">Reject</button>
          </template>
        </template>
      </div>
    </div>
  </div>

  <!-- Approved Collaboration-->
  <div v-if="showCollaboration" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Collaboration</h3>
        <button @click="showCollaboration = null" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <loading-component v-if="loading.dataspace" size="big" :show="loading.dataspace"></loading-component>
        <template v-else>
          <div class="responsible-info">
            <p><span class="bold">Status:</span> {{ selectedCollaboration.status }}</p>
            <p><span class="bold">Established At:</span> {{ new Date(selectedCollaboration.establishedAt).toLocaleDateString()  }}</p>
            <p><span class="bold">Expiration Date:</span> {{ new Date(selectedCollaboration.expirationDate).toLocaleDateString() }}</p>
          </div>
          <div class="responsible-info">
            <h4>With Dataspace:</h4>
            <p>♻️ {{ selectedCollaboration.dataspace.name }}</p>
            <p>🌐 {{ selectedCollaboration.dataspace.did }}</p>
          </div>
          <div class="responsible-info">
            <h4>Responsible Contact</h4>
            <p>👤 {{ selectedCollaboration.dataspace.responsible.name }}</p>
            <p>📧 {{ selectedCollaboration.dataspace.responsible.email }}</p>
          </div>
          <p class="description">
            <span class="bold">DID:</span> {{ selectedCollaboration.dataspace.did }}
          </p>
          
          <div v-if="loading.customProperties" class="responsible-info">
            <loading-component size="medium" :show="loading.customProperties"></loading-component>
          </div>
          <template v-else>
            <p v-for="(property, index) in selectedCollaboration.dataspace.customProperties" :key="index"
               class="description">
              <span v-if="property.htmlControl == 'textarea'"><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
              <span v-else-if="property.htmlControl == 'select'"><span class="bold">{{ property.text }}:</span> {{ fnSelectText(property.value) }}</span>
              <span v-else-if="property.htmlControl == 'tag-control'"><span class="bold">{{ property.text}}:</span> {{ fnTagText(property.value) }}</span>
              <span v-else><span class="bold">{{ property.text }}:</span> {{ property.value }}</span>
            </p>
          </template>
          <members-table-component :dataspaceId="selectedCollaboration.dataspace.id" @onError="fnShowToast"></members-table-component>
          <div v-if="loading.documents" class="responsible-info">
            <loading-component size="medium" :show="loading.documents"></loading-component>
          </div>
          <template v-else>
            <div v-if="fnArrayHasValue(selectedCollaboration['documents'])" class="responsible-info">
              <file-table-component v-model="selectedCollaboration.documents" :hideDelete="true" :showTitle="true"
                                    :dataspaceId="selectedCollaboration.dataspace.id" :hideColumns="true"
                                    @onDownload="fnShowToast" @onDelete="fnShowToast" @onError="fnShowToast" />
            </div>
          </template>
          <button @click="fnRemoveCollaboration(selectedCollaboration)" class="action-btn half error">
            End Collaboration
          </button>
        </template>
      </div>
    </div>
  </div>

  <!-- Search Component -->
  <div v-if="openSearchBar" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>Search Component</h3>
        <button @click="openSearchBar = false" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <div class="form-group">
          <label class="form-label">Dataspace Name: </label>
          <input v-model="search.name" type="text" class="form-input" />
        </div>
        <div class="form-group">
          <label class="form-label">Industrial Sector: </label>
          <tag-component inputClass="form-input" name="industrial-component"
                         :modelValue="search.industrialSector" @updateModelValue="search.industrialSector=$event.detail"
                         :allowCustom="false" :apiBase="$apiBase" :suggestion="industryData"
                         :optionsArray="industryList" :tagsLoading="search.tagsLoading"
                         @evFocusNext="$refs.txtSearchDesc.focus()" @evError="fnTagError"></tag-component>
          <!--<tag-input-component inputClass="form-input" name="industrial-component"
                       v-model="search.industrialSector" :allowCustom="false"
                       :optionsArray="industryList" @onFocusNext="$refs.txtSearchDesc.focus()"
                       :suggestion="industryData" :tagsLoading="search.tagsLoading" />-->
        </div>
        <div class="form-group">
          <label class="form-label">Description</label>
          <input v-model="search.description" type="text" class="form-input" ref="txtSearchDesc" />
        </div>
        <div class="form-group">
          <label class="form-label">Tags</label>
          <tag-component inputClass="form-input" name="tag-component" 
                         :modelValue="search.tags" @updateModelValue="search.tags=$event.detail"
                         :allowCustom="false" :apiBase="$apiBase" :suggestion="tagData"
                         @evFocusNext="$refs.btnSearch.focus()" @evError="fnTagError"></tag-component>
          <!--<tag-input-component inputClass="form-input" name="tag-component" :optionsArray="false"
                               v-model="search.tags" :allowCustom="false" @onFocusNext="$refs.btnSearch.focus()"
                               :suggestion="tagData" />-->
        </div>
        <div class="form-group">
          <button @click="fnSearchDataspace" class="action-btn half" ref="btnSearch">
            Search
          </button>
          <button @click="fnClearFilters" class="action-btn half" ref="btnClear">
            Clear
          </button>
        </div>
      </div>
    </div>
  </div>

  <dataspace-component :isOpen="showMyDataspace" :dataspace="myDataspace" :currentUser="currentUser" :organization="organization"
                       @onClose="fnCloseDataspace" @onSave="fnSavedDataspace" @onUpdate="fnUpdateDataspace" @onError="fnError" />

  <dataspace-read-only-component :isOpen="showRoDataspace" :dataspace="myDataspace" :currentUser="currentUser"
                                 @onClose="fnCloseRoDataspace" @onError="fnError" />
  
  <toast-component :show="toast.show" :title="toast.title"
                   :message="toast.message" :severity="toast.severity" @onClose="fnCloseToast" />
  
  <policy-agreement-component :dataspaceAgreement="policyAgreement.collaboration"
                              :isOpen="policyAgreement.isOpen" @onClose="fnClosePolicy" />

</template>

<script>
  import ToastComponent from "@/components/ToastComponent.vue";
  import DataspaceComponent from "@/components/DataspaceComponent.vue";
  import DataspaceReadOnlyComponent from "@/components/DataspaceReadOnlyComponent.vue";
  import PolicyAgreementComponent from "@/components/PolicyAgreementComponent.vue";
  import LoadingComponent from "@/components/LoadingComponent.vue";
  //import MultiSelectComponent from "@/components/MultiSelectComponent.vue";
  import DataspaceCardComponent from "@/components/DataspaceCardComponent.vue";
  import MembersTableComponent from "@/components/MembersTableComponent.vue";
  import FileTableComponent from '@/components/FileTableComponent.vue';
  import Constants from "@/utils/Constants.js";

  import { arrayHasValue, stringHasValue, capitalizeFirstLetter } from '@/utils/Utils';
  import { userService } from "@/services/UserService.js";

  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent,
      DataspaceComponent,
      DataspaceReadOnlyComponent,
      PolicyAgreementComponent,
      LoadingComponent,
      MembersTableComponent,
      DataspaceCardComponent,
      FileTableComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        dataspaces: [],
        filteredDataspaces: [],
        searchTerm: '',
        myDataspace: {
          responsible: {}
        },
        myDataspaces: [],
        showMyDataspace: false,
        selectedDataspace: undefined,
        selectedRequest: undefined,
        selectedCollaboration: undefined,
        showSelected: false,
        showRequest: false,
        showCollaboration: false,
        showSearchBar: false,
        openSearchBar: false,
        expandAvailable: true,
        expandRequest: true,
        expandApproved: true,
        currentUser: { authority: false },
        collaborationList: [],
        requestList: [],
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        },
        policyAgreement: {
          isOpen: false,
          policy: undefined
        },
        organization: {},
        showRoDataspace: false,
        customProperties: undefined,
        loading: {
          myDataspaces: true,
          available: false,
          requested: false,
          approved: false,
          dataspace: false,
          documents: false,
          customProperties: false
        },
        search: {
          name: "",
          industrialSector: "",
          description: "",
          tags: "",
          tagsLoading: true
        },
        tagData: {
          input: true,
          limit: 10,
          async: true,
          urlGet: "/tags/list/DATASPACE",
          arrayProperty: undefined,
          urlUpdate: undefined
        },
        industryData: {
          input: true,
          limit: 10,
          //async: true,
          async: false,
          //urlGet:"/catalogs/get/type/INDUSTRY"
          urlGet: undefined,
          arrayProperty: undefined,
          urlUpdate: undefined,
          allowCustom: false
        },
        industryList: undefined,
        timeoutId: undefined
      };
    },
    watch: {
      kUser(newValue) {
        //console.log(newValue);
        if (newValue && newValue["authenticated"] === true) {
          //console.log("Reloading Collaboration page...");
          this.fnLoad();
        }
      },
      showSelected(value) {
        if (value == false) {
          this.selectedDataspace = undefined;
        }
      },
      showRequest(value) {
        if (value == false) {
          this.selectedRequest = null;
        }
      },
      showCollaboration(value) {
        if (value == false) {
          this.selectedCollaboration = null;
        }
      },
      /*searchTerm(newVal) {
        this.filteredDataspaces = this.dataspaces.filter(dataspace => dataspace.name.toLowerCase().includes(newVal.toLowerCase()));
      }*/
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    computed: {
      filteredDataspacesList() {
        if (!this.searchTerm) return this.dataspaces;
        const searchTerm = this.searchTerm.toLowerCase();
        return this.dataspaces.filter(dataspace =>
          dataspace.name.toLowerCase().includes(searchTerm)
        );
      }
    },
    methods: {
      fnLoad() {
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {

          this.currentUser = user;
          this.$emit("updateEvent", Constants.ApplicationEvents.USER, this.currentUser);

          if (user) {

            if (stringHasValue(user["dataspaceId"])) {
              // Load dataspace from API
              this.loading.myDataspaces = true;
              this.loading.available = true;
              this.loading.requested = true;
              this.loading.approved = true;

              this.fnLoadDataspaces();
              this.fnLoadCollaborations();
              this.fnLoadRequests();
              this.fnLoadDataspace([user["dataspaceId"]]);
            }

            if (stringHasValue(user["organizationId"])) {
              this.fnLoadOrganization(user["organizationId"]);
            }
            else {
              this.organization = {
                id: undefined,
                dataspaceId: undefined,
                responsible: {
                  name: `${this.currentUser["firstName"]} ${this.currentUser["lastName"]}`,
                  email: this.currentUser["email"],
                },
                updatedBy: this.currentUser["username"],
              };

              if (arrayHasValue(this.kUser["tokenParsed"]["organization"])) {
                this.organization.name = this.kUser["tokenParsed"]["organization"][0];
              }
              this.loading.myDataspaces = false;
            }
          }
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      fnLoadOrganization(orgId) {
        this.$axios.doGet(`${this.$apiBase}/organizations/get/${orgId}`)
          .then(response => {
            //console.log(response);
            this.organization = response;
            if (this.organization && arrayHasValue(this.organization["dataspaces"])) {
              console.log("Organization:", this.organization);
              this.fnLoadDataspace(this.organization["dataspaces"].map(item => item.dataspaceId));
            }
            else {
              this.loading.myDataspaces = false;
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading the Organization information.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.myDataspaces = false;
          });
      },
      fnLoadDataspace(dataspaces) {
        this.loading.myDataspaces = true;
        this.myDataspaces = [];
        console.log("Dataspace List: ", dataspaces);
        if (arrayHasValue(dataspaces)) {
          this.$axios.doPost(`${this.$apiBase}/dataspaces/list`, dataspaces)
            //this.$axios.doGet(`${this.$apiBase}/dataspaces/get/${dataspaceId}`)
            .then(response => {
              console.log(response);
              if (arrayHasValue(response)) {
                this.myDataspaces = response;
              }
              this.loading.myDataspaces = false;
            })
            .catch(error => {
              this.loading.myDataspaces = false;
              this.fnShowToast("Unexpected error.", "Error when loading the Dataspace information.", Constants.ToastValues.DANGER);
              console.error(error.response);
            });
        }
        else {
          this.loading.myDataspaces = false;
        }
      },
      async fnLoadDataspaces() {
        this.dataspaces = [];
        // Load custom properties for entity.
        this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/available/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            //console.log(response);

            if (response && arrayHasValue(response)) {
              this.dataspaces = response.filter(item =>
                this.currentUser && item["id"] != this.currentUser["dataspaceId"]
              );
              this.filteredDataspaces = [...this.dataspaces];

              /*
              // Find and set myDataspace
              const myDs = response.find(item =>
                this.currentUser && item["id"] === this.currentUser["dataspaceId"]
              );
              if (myDs) {
                this.myDataspace = myDs;
              }*/
            }
            this.loading.available = false;
          })
          .catch(error => {
            this.loading.available = false;
            this.fnShowToast("Unexpected error.", "Error when getting 'available dataspaces'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      async fnLoadCollaborations() {
        this.collaborationList = [];
        // Load custom properties for entity.
        this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/approved/${this.currentUser["dataspaceId"]}`)
          .then(response => {
            //console.log(response);

            if (response && arrayHasValue(response)) {
              response.forEach((item) => {
                this.collaborationList.push(item);
              });
            }
            this.loading.approved = false;
          })
          .catch(error => {
            this.loading.approved = false;
            this.fnShowToast("Unexpected error.", "Error when getting 'approved dataspaces'.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      async fnLoadRequests() {
        this.requestList = [];
        // Load custom properties for entity.
        this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/requested/${this.currentUser["dataspaceId"]}`)
          .then(response => {

            if (response && arrayHasValue(response)) {
              response.forEach((item) => {
                this.requestList.push(item);
              });
            }
            this.loading.requested = false;
          })
          .catch(error => {
            this.loading.requested = false;
            this.fnShowToast("Unexpected error.", "Error when getting 'dataspaces' with collaboration request.", Constants.ToastValues.DANGER);
            console.error(error.response);
          });
      },
      fnGetCustomProperties(dataspace) {
        var props = this.customProperties;
        dataspace.properties = dataspace.properties || {};
        this.customProperties.forEach((property, index) => {
          props[index]["value"] = dataspace.properties[property.name] ?? "";
        });
        return props;
      },
      fnLoadCustomProperties(dataspace) {

        dataspace["customProperties"] = {};
        if (this.customProperties == undefined) {
          this.$axios.doGet(this.$apiBase + '/configuration/entity/dataspaces')
            .then(response => {
              if (response && arrayHasValue(response.additionalProperties)) {

                this.customProperties = response.additionalProperties.sort((a, b) => (a.orderIndex ?? 0) - (b.orderIndex ?? 0));
                dataspace["customProperties"] = this.fnGetCustomProperties(dataspace);
                this.loading.customProperties = false;
              }
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
              console.error(error);
              this.loading.customProperties = false;
            });
        }
        else {
          dataspace["customProperties"] = this.fnGetCustomProperties(dataspace);
          this.loading.customProperties = false;
        }
      },
      fnSelectDataspace(dataspace) {
        this.loading.dataspace = true;
        this.loading.customProperties = true;
        this.loading.documents = true;



        dataspace["documents"] = [];
        this.selectedDataspace = dataspace;
        this.showSelected = true;
        this.loading.dataspace = false;
        // Load custom properties for entity.
        this.fnLoadCustomProperties(this.selectedDataspace);
        this.fnLoadDocuments(this.selectedDataspace, dataspace);
      },
      fnSelectRequest(dataspace) {

        this.loading.dataspace = true;
        this.loading.customProperties = true;
        this.loading.documents = true;

        this.showRequest = true;
        this.selectedRequest = {};

        this.$axios.doGet(`${this.$apiBase}/collaboration/request/${this.currentUser["dataspaceId"]}/${dataspace["id"]}`)
          .then(response => {
            //console.log("fnSelectRequest", response);
            response["documents"] = [];

            if (response.approve.dataspaceId === this.currentUser['dataspaceId']) {
              response["dataspace"] = response.request.dataspace;
            }
            else {
              response["dataspace"] = response.approve.dataspace;
            }

            this.selectedRequest = response;
            this.loading.dataspace = false;
            this.fnLoadCustomProperties(this.selectedRequest.dataspace);
            this.fnLoadDocuments(this.selectedRequest, dataspace);
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'Collaboration Request'.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.dataspace = false;
            this.loading.customProperties = false;
            this.loading.documents = false;
          });
      },
      fnRequestCollaboration(dataspace) {
        //console.log("Selected Dataspace:", dataspace);
        //console.log("Dataspaces:", this.dataspaces);
        var connection =
        {
          requestedByUser: this.currentUser.username,
          requestedByDataspace: this.currentUser.dataspaceId,
          requestedToDataspace: dataspace.id
        };

        this.$axios.doPost(this.$apiBase + '/collaboration/request', connection)
          .then(response => {
            //console.log(response);
            if (response && response["success"]) {
              
              this.dataspaces.splice(this.dataspaces.findIndex(item => item.id === dataspace.id), 1);
              this.filteredDataspaces = this.dataspaces;

              this.requestList.push(dataspace);

              this.showSelected = false;
              this.selectedDataspace = undefined;
              this.fnShowToast("Success requesting collaboration.", "The collaboration request was send.", Constants.ToastValues.INFO);
            }
            else {
              this.fnShowToast("Error when requesting collaboration.", response.message, Constants.ToastValues.DANGER);
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when requesting collaboration.", Constants.ToastValues.DANGER);
            console.log(error);
          });
      },
      fnCollaborationDecision(decision, decisionText) {
        this.$axios.doPost(this.$apiBase + '/collaboration/decision', decision)
          .then(response => {
            //console.log(response);
            if (response && response["acknowledged"]) {

              if (Constants.CollaborationRequestStatus.APPROVED == decision.decision) {
                this.fnShowToast(`Success ${decisionText} collaboration.`, `The collaboration with the dataspace '${this.selectedRequest.request.dataspace.name}' was ${decision.decision}.`, Constants.ToastValues.INFO);
                this.collaborationList.push(this.selectedRequest.request.dataspace);
              }
              else if (Constants.CollaborationRequestStatus.REJECTED == decision.decision) {
                this.fnShowToast(`Success ${decisionText} collaboration.`, `The collaboration with the dataspace '${this.selectedRequest.request.dataspace.name}' was ${decision.decision}.`, Constants.ToastValues.WARNING);
                this.dataspaces.push(this.selectedRequest.request.dataspace);
              }

              this.requestList.splice(this.requestList.findIndex(v => v.id == this.selectedRequest.request.dataspaceId), 1);

              this.showRequest = false;
              this.selectedRequest = undefined;
            }
            else {
              this.fnShowToast(`Error when ${decisionText} collaboration.`, response.message, Constants.ToastValues.DANGER);
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", `Error when ${decisionText} collaboration.`, Constants.ToastValues.DANGER);
            console.log(error);
          });
      },
      fnApproveCollaboration(request) {
        var decision = {
          collaborationRequestId: request["id"],
          username: this.currentUser.username,
          decision: Constants.CollaborationRequestStatus.APPROVED
        };
        this.fnCollaborationDecision(decision, "approving");
      },
      fnRejectCollaboration(request) {
        var decision = {
          collaborationRequestId: request["id"],
          username: this.currentUser.username,
          decision: Constants.CollaborationRequestStatus.REJECTED
        };
        this.fnCollaborationDecision(decision, "rejecting");
      },
      fnSelectCollaboration(dataspace) {

        this.loading.dataspace = true;
        this.loading.customProperties = true;
        this.loading.documents = true;

        this.showCollaboration = true;

        this.selectedCollaboration = undefined;
        //console.log(`${this.$apiBase}/collaboration/item/${this.currentUser["dataspaceId"]}/${dataspace["id"]}`);
        this.$axios.doGet(`${this.$apiBase}/collaboration/item/${this.currentUser["dataspaceId"]}/${dataspace["id"]}`)
          .then(response => {
            //console.log("fnSelectRequest", response);
            response["documents"] = [];
            this.selectedCollaboration = response;
            this.loading.dataspace = false;

            this.fnLoadCustomProperties(this.selectedCollaboration.dataspace);
            this.fnLoadDocuments(this.selectedCollaboration, dataspace);
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting Dataspace 'Collaboration'.", Constants.ToastValues.DANGER);
            console.error(error.response);
            this.loading.dataspace = false;
            this.loading.customProperties = false;
            this.loading.documents = false;
          });
      },
      fnLoadDocuments(selected, dataspace) {
        this.loading.documents = true;
        if (stringHasValue(dataspace.id)) {

          this.$axios.doGet(`${this.$apiBase}/upload-files/public/${dataspace.id}`)
            .then(response => {
              console.log("fnLoadDocuments - response: ", response);
              selected.documents = response || [];
              this.loading.documents = false;
            })
            .catch(error => {
              this.fnShowToast("Unexpected error.", "Error when loading the Dataspace documents.", Constants.ToastValues.DANGER);
              console.error(error.response);
              this.loading.documents = false;
            });
        }
        else {
          this.loading.documents = false;
        }
      },
      fnRemoveCollaboration(collaboration) {
        var entity = {
          collaborationId: collaboration["id"],
          username: this.currentUser.username
        };

        this.$axios.doPost(this.$apiBase + '/collaboration/remove', entity)
          .then(response => {
            //console.log(response);

            if (response && response["acknowledged"]) {

              this.fnShowToast(`Success cancelling collaboration.`, `The collaboration with the dataspace '${this.selectedCollaboration.dataspace.name}' was CANCELLED.`, Constants.ToastValues.WARNING);

              this.dataspaces.push(this.selectedCollaboration.dataspace);
              this.collaborationList.splice(this.collaborationList.findIndex(v => v.id == this.selectedCollaboration.dataspace.id), 1);
              this.selectedCollaboration = null;
            }
            else {
              this.fnShowToast("Unexpected error.", `Error when cancelling collaboration.`, Constants.ToastValues.DANGER);
              console.log(response);
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", `Error when cancelling collaboration.`, Constants.ToastValues.DANGER);
            console.log(error);
          });
      },
      fnCloseDataspace() {
        this.showMyDataspace = false;
      },
      fnShowMyDataspace(dataspace) {
        if (this.currentUser.authority) {
          //this.showMyDataspace = true;
          this.$router.push({ name: "register-dataspace" });
        }
        else {
          this.myDataspace = dataspace;
          this.showRoDataspace = true;
        }
      },
      fnCloseRoDataspace() {
        this.showRoDataspace = false;
        this.myDataspace = { responsible: {} };
      },
      fnError(title, description, error) {
        this.fnShowToast(title, description, Constants.ToastValues.DANGER);
        console.error(error);
      },
      fnTagError(message) {
        this.fnShowToast(message.title, message.message, Constants.ToastValues.DANGER);
      },
      fnSavedDataspace(dataspaceId) {
        this.currentUser["dataspaceId"] = dataspaceId;
        this.fnShowToast("Success registering dataspace.", "The dataspace was registered.", Constants.ToastValues.INFO);

        this.fnLoad();
        this.showMyDataspace = false;
      },
      fnUpdateDataspace() {
        this.fnShowToast("Success updating dataspace.", "The dataspace was Updated.", Constants.ToastValues.INFO);

        this.fnLoad();
        this.showMyDataspace = false;
      },
      fnOpenPolicyAgreement(dataspace) {
        //console.log("dataspace: ", dataspace);
        this.policyAgreement.isOpen = true;
        this.policyAgreement.collaboration = dataspace;
      },
      fnClosePolicy() {
        this.policyAgreement.isOpen = false;
        this.policyAgreement.policy = undefined;
      },
      fnRegisterDataspace() {
        this.$router.push({ name: "register-dataspace" });
      },
      fnLinkToDataspace() {
        this.$router.push({ name: "register-company" });
      },
      fnGetSelectProperty(dataspace, property) {
        var result = "";
        if (dataspace["properties"] && dataspace["properties"][property]) {
          result = dataspace["properties"][property]["text"] ?? dataspace["properties"][property];
        }
        return result;
      },
      fnLoadIndustry() {
        this.industryList = [];
        this.search.tagsLoading = true;
        console.log("Calling Industry REST API");
        this.$axios.doGet(`${this.$apiBase}/catalogs/get/type/INDUSTRY`)
          .then(response => {
            //console.log("fnLoadIndustry", response);
            if (response != undefined) {
              var items = response["items"];
              //console.log("items", items);
              if (arrayHasValue(items)) {
                // Sort items alphabetically by text property
                items.sort((a, b) => a.text.localeCompare(b.text.toLowerCase()));
                for (const item of items) {
                  this.industryList.push(item.text);
                }
              }
            }
            this.search.tagsLoading = false;
            //console.log("this.industryList", this.industryList);
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when loading Industry Catalog.", Constants.ToastValues.DANGER);
            console.error(error);
            this.search.tagsLoading = false;
          });
      },
      fnSearchOpen() {
        this.openSearchBar = true;
        if (!arrayHasValue(this.industryList)) {
          this.fnLoadIndustry();
        }
        else {
          this.search.tagsLoading = false;
        }
      },
      fnDeleteParameter(parameter) {
        if (parameter == 'search-name') {
          this.search.name = "";
        }
        else if (parameter == 'search-description') {
          this.search.description = "";
        }
        else if (parameter == 'search-tags') {
          this.search.tags = [];
        }
        else if (parameter == 'search-industrial') {
          this.search.industrialSector = [];
        }
        if (stringHasValue(this.search.name) ||
          stringHasValue(this.search.description) ||
          arrayHasValue(this.search.tags) ||
          arrayHasValue(this.search.industrialSector)) {
          this.fnSearchDataspace();
        }
        else {
          this.fnClearFilters();
        }
      },
      fnClearFilters() {
        this.search.name = "";
        this.search.industrialSector = [];
        this.search.description = "";
        this.search.tags = [];
        this.search.tagsLoading = false;
        this.showSearchBar = false;
        this.openSearchBar = false;
        this.filteredDataspaces = this.dataspaces;
      },
      fnSearchDataspace() {

        if (this.search != undefined) {
          this.loading.available = true;
          this.showSearchBar = true;
          this.openSearchBar = false;
          this.filteredDataspaces = [];
          this.searchTerm = "";
          //this.loading.searching = true;
          this.$axios.doPost(`${this.$apiBase}/collaboration/dataspaces/search/${this.currentUser["dataspaceId"]}`, this.search)
            .then(response => {
              //console.log(response);

              if (response && arrayHasValue(response)) {
                this.filteredDataspaces = response.filter(item =>
                  this.currentUser && item["id"] != this.currentUser["dataspaceId"]
                );
              }
              this.loading.available = false;
              //this.loading.searching = false;
            })
            .catch(error => {
              this.loading.available = false;
              //this.loading.searching = false;
              this.fnShowToast("Unexpected error.", "Error when getting 'available dataspaces'.", Constants.ToastValues.DANGER);
              console.error(error.response);
            });
        }
      },
      fnQuickSearch() {
        clearTimeout(this.timeoutId); // Clear previous timeout
        this.timeoutId = setTimeout(() => {
          this.fnClearFilters();
          if (stringHasValue(this.searchTerm)) {
            this.filteredDataspaces = [];
            this.loading.available = true;
            //this.loading.searching = true;
            this.$axios.doGet(`${this.$apiBase}/collaboration/dataspaces/quick-search/${this.currentUser["dataspaceId"]}/${this.searchTerm}`)
              .then(response => {
                //console.log(response);

                if (response && arrayHasValue(response)) {
                  this.filteredDataspaces = response.filter(item =>
                    this.currentUser && item["id"] != this.currentUser["dataspaceId"]
                  );
                }
                this.loading.available = false;
                //this.loading.searching = false;
              })
              .catch(error => {
                this.loading.available = false;
                //this.loading.searching = false;
                this.fnShowToast("Unexpected error.", "Error when getting 'available dataspaces'.", Constants.ToastValues.DANGER);
                console.error(error.response);
              });
          }
        }, 500);
      },
      fnGetTags(dataspace, limit) {
        var result = "";
        if (dataspace["properties"]) {
          var tags = dataspace["properties"]["tagList"];
          if (arrayHasValue(tags)) {
            var values = tags;
            if (tags.length > limit) {
              values = tags.slice(0, limit);
            }
            result = values.join(", ");
          }
        }
        return result;
      },
      fnSelectText(value) {
        if (value) {
          return value["text"];
        }
        return "";
      },
      fnTagText(value) {
        if (arrayHasValue(value)) {
          return value.join(", ");
        }
        return "";
      },
      fnStringHasValue(value) {
        return stringHasValue(value);
      },
      fnArrayHasValue(value) {
        return arrayHasValue(value);
      },
      fnCapText(text) {
        return capitalizeFirstLetter(text);
      },
      fnShowToast(title, message, severity) {
        // Show the toast
        this.toast.title = title;
        this.toast.message = message;
        this.toast.severity = severity;
        this.toast.show = true;
      },
      fnCloseToast() {
        this.toast.show = false;
        this.toast.title = "";
        this.toast.message = "";
        this.toast.severity = "";
      },
    }
  }
</script>

<style scoped>
  .collaboration-container {
    max-width: 1200px;
    margin: 2rem auto;
    padding: 2rem;
  }

  .section-title {
    margin-bottom: 0;
  }

  
  /*.empty-state {
    padding: 3rem;
  }
  .description {
    margin-bottom: 1rem;
  }
  */

  .form-group {
    margin-top: 0.5rem;
  }

  @media (max-width: 768px) {
    .collaboration-container {
      padding: 1rem;
    }

    .dataspace-list {
      grid-template-columns: 1fr;
    }
  }

  /* Search container styles */
  .search-wrapper {
    position: relative;
    width: 300px;
  }

  .search-input {
    width: 100%;
    padding: 0.8rem 2.5rem 0.8rem 0.8rem;
    border: 2px solid #e0e0e0;
    border-radius: 6px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
    background-color: #fff;
    color: #374151;
  }

  .search-input:focus {
    outline: none;
    border-color: var(--primary-color);
  }

  .search-icon {
    position: absolute;
    right: 0.8rem;
    top: 50%;
    transform: translateY(-50%);
    color: #9ca3af;
    pointer-events: none;
  }

  .search-parameter {
    display: inline;
    line-height: 1rem;
    margin: 0.25rem;
    font-size: small;
    border: 2px solid var(--primary-color);
    border-radius: 6px;
    padding: 0.25rem;
  }

  .search-title {
    display: inline;
    line-height: 1rem;
    padding-top: 0.6rem;
    font-size: small;
    color: white;
  }

  .search-clear {
    font-weight: bold;
    text-decoration: underline;
    cursor: pointer;
    display: inline;
    line-height: 1rem;
    padding-top: 0.6rem;
    font-size: small;
    color: white;
  }

  .search-container {
    border: 2px solid var(--primary-color);
    background-color: var(--secondary-color);
    padding: 0.25rem;
    margin-bottom: 1rem;
    display: flex;
    border-radius: 6px;
    /*justify-content: flex-end;*/
  }

  .delete {
    color: white;
    background: none;
    outline: none;
    border: none;
    cursor: pointer;
    display: inline-block;
    margin-left: 0.5rem;
  }
</style>
