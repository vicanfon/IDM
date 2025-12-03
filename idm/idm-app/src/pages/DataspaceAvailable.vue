<template>
  <div class="collaboration-container">
    <h2 class="section-title">My dataspaces in DS2</h2>
    <div v-if="dataspaces.length === 0" class="empty-state">
      <p>No dataspaces found. Register a dataspace first!</p>
    </div>
    <div v-else>
      <ul class="dataspace-list">
        <li v-for="dataspace in dataspaces"
            :key="dataspace.id"
            class="dataspace-card"
            @click="selectDataspace(dataspace)">
          <div class="card-header">
            <h3 class="dataspace-name">{{ dataspace.name }}</h3>
            <span class="ds2-id">ID: {{ dataspace.id }}</span>
          </div>
          <p class="dataspace-did">DID: {{ dataspace.did }}</p>
        </li>
      </ul>
    </div>

    <div v-if="selectedDataspace" class="modal-overlay">
      <div class="modal-content">
        <div class="modal-header">
          <h3>{{ selectedDataspace.name }}</h3>
          <button @click="selectedDataspace = null" class="close-btn">&times;</button>
        </div>

        <div class="modal-body">
          <form id="frmRegister" name="frm-register" ref="frmRegister" @submit.prevent="fnSubmitForm" class="registration-form">
            <div class="form-grid">
              <div class="form-group">
                <label class="form-label">Dataspace Name</label>
                <!--<span v-if="!$v.selectedDataspace.name.required">Dataspace Name is required.</span>-->
                <input v-model="selectedDataspace.name" type="text" class="form-input" required>
              </div>

              <div class="form-group">
                <label class="form-label">Issuer DID</label>
                <!--<span v-if="!$v.selectedDataspace.did.required">DID is required.</span>
                <span v-if="!$v.selectedDataspace.did.pattern">Invalid DID format.</span>-->
                <input v-model="selectedDataspace.did" type="text" class="form-input">
              </div>

              <div class="form-group">
                <label class="form-label">Responsible Name</label>
                <!--<span v-if="!$v.selectedDataspace.responsibleName.required">Responsible  is required.</span>-->
                <input v-model="selectedDataspace.responsible.name" type="text" class="form-input" required>
              </div>

              <div class="form-group">
                <label class="form-label">Responsible Email</label>
                <!--<span v-if="!$v.selectedDataspace.responsibleEmail.required">Email is required.</span><span v-if="!$v.selectedDataspace.responsibleEmail.email">Invalid email format.</span>-->
                <input v-model="selectedDataspace.responsible.email" type="email" class="form-input" required>
              </div>
              <!--Here we will put additiona values--->

              <div v-for="(property, index) in entityProperties" :key="index" class="form-group">
                <label class="form-label">{{ property.text }}</label>
                <!--<span v-if="!$v.selectedDataspace.responsibleEmail.required">Email is required.</span><span v-if="!$v.selectedDataspace.responsibleEmail.email">Invalid email format.</span>-->

                <textarea v-if="property.htmlControl=='textarea'" v-model="property.value" class="form-input" rows="3"></textarea>
                <input v-if="property.htmlControl=='input-email'" v-model="property.value" type="email" class="form-input" />
                <input v-if="property.htmlControl=='input-text'" v-model="property.value" type="text" class="form-input" />
              </div>
            </div>
            <button type="submit" class="submit-btn">Update Dataspace</button>
          </form>
          <p class="description">{{ selectedDataspace.description }}</p>
        </div>
      </div>
    </div>

  </div>

  <toast-component :show="toast.show" :title="toast.title"
                   :message="toast.message" :severity="toast.severity"
                   @onClose="fnCloseToast">
  </toast-component>
</template>

<script>
  import ToastComponent from "@/components/ToastComponent.vue";
  import { useVuelidate } from '@vuelidate/core';
  import { required, email } from '@vuelidate/validators';
  
  //import { localStorageService } from "@/services/LocalStorageService.js";
  import { userService } from "@/services/UserService.js";
  
  import { arrayHasValue } from '@/utils/Utils';
  import Constants from "@/utils/Constants.js";

  export default {
    emits: ["updateEvent"],
    components: {
      ToastComponent
    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        dataspaces: [],
        selectedDataspace: null,
        entityProperties: [],
        currentUser: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        }
      }
    },
    setup() {
      return { v$: useVuelidate() };
    },
    watch: {
      kUser(newValue) {
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      }
    },
    validations() {
      return {
        selectedDataspace: {
          name: { required },
          //did: { required, pattern: didWebPattern },
          did: { required },
          responsible: { name: { required }, email: { required, email } }
        }
      };
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      async fnLoad() {
        // Load dataspace from API
        userService.getUser(this.$apiBase).then(user => {
          this.currentUser = user;
          this.fnLoadDataspaces();
        }).catch(error => {
          this.fnShowToast("Unexpected error.", "Error when loading 'User' data.", Constants.ToastValues.DANGER);
          console.error(error);
        });
      },
      async fnLoadDataspaces() {
        this.dataspaces = [];
        //console.log(this.currentUser);
        // Load custom properties for entity.
        this.$axios.doGet(this.$apiBase + '/dataspaces/list')
          .then(response => {
            //console.log(response);

            if (response && arrayHasValue(response)) {
              response.forEach((item) => {
                if (this.currentUser && item["id"] == this.currentUser["dataspaceId"]) { 
                  this.dataspaces.push(item);
                }
              });
            }
            // this.dataspaces = response;
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'dataspaces'.", Constants.ToastValues.DANGER);
            console.error(error);
          });
      },
      selectDataspace(dataspace) {
        //this.selectedDataspace = dataspace;
        this.selectedDataspace = dataspace;
        this.fnLoadCustomProperties();
        //console.log(dataspace);
      },
      fnLoadCustomProperties() {
        // Load custom properties for entity.
        this.$axios.doGet(this.$apiBase + '/configuration/entity/dataspaces')
          .then(response => {
            //console.log(response);

            if (response && arrayHasValue(response.additionalProperties)) {

              this.entityProperties = response.additionalProperties;

              this.selectedDataspace.properties = this.selectedDataspace.properties || {};
              this.entityProperties.forEach((property, index) => {
                this.entityProperties[index]["value"] = this.selectedDataspace.properties[property.name] ?? "";
              });
            }
          })
          .catch(error => {
            this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
            console.error(error);
          });
      },
      fnSubmitForm() {
        this.v$.$validate()
          .then((result) => {
            console.log("Validate result: ", result);
            // Form is valid, proceed with submission
            //this.ds2Id = this.generateToken();
            if (result) {
              let entity = this.fnGetEntity();

              this.$axios.doPost(this.$apiBase + '/dataspaces/update', entity)
                .then(response => {
                  console.log(response);

                  //this.success = true;
                  this.fnShowToast("Save Successfull", "Dataspace updated successfully!", Constants.ToastValues.INFO);

                  this.$refs.frmRegister.reset();
                  //this.v$.$reset();
                })
                .catch(error => {
                  this.fnShowToast("Unexpected error.", "Error when registering dataspaces.", Constants.ToastValues.DANGER);
                  console.log(error);
                });
            }
            else {
              console.log(this.v$.$errors);
            }
          })
          .catch(error => {
            console.log(error);
          });
      },
      fnGetEntity() {

        if (arrayHasValue(this.entityProperties)) {
          this.entityProperties.forEach((property) => {
            this.selectedDataspace.properties[property.name] = property.value;
          });
        }

        return this.selectedDataspace;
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
      }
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
    color: var(--primary-color);
    text-align: center;
    margin-bottom: 2rem;
    font-size: 2rem;
  }

  .dataspace-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 1.5rem;
    list-style: none;
  }

  .dataspace-card {
    background: white;
    padding: 1.5rem;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
  }

    .dataspace-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
  }

  .dataspace-name {
    color: var(--primary-color);
    font-size: 1.1rem;
    margin: 0;
  }

  .ds2-id {
    font-size: 0.8rem;
    color: #666;
    background: #f5f5f5;
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
  }

  .dataspace-did {
    color: #666;
    font-size: 0.9rem;
    word-break: break-all;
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
    width: 90%;
    max-width: 800px;
    border-radius: 12px;
    padding: 2rem;
    position: relative;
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

  .description {
    color: #666;
    line-height: 1.6;
    margin-bottom: 1.5rem;
  }

  .empty-state {
    text-align: center;
    padding: 3rem;
    background: white;
    border-radius: 8px;
    color: #666;
  }

  @media (max-width: 768px) {
    .collaboration-container {
      padding: 1rem;
    }

    .dataspace-list {
      grid-template-columns: 1fr;
    }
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

  @media (max-width: 768px) {
    .form-grid {
      grid-template-columns: 1fr;
    }

    .form-container {
      margin: 1rem;
      padding: 1.5rem;
    }
  }

</style>
