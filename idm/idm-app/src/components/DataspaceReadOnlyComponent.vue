<template>
  <div v-if="visible" class="modal-overlay">
    <div class="modal-content max-width-800">
      <div class="modal-header">
        <h3>{{ entity.name }}</h3>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label"><span class="bold">Dataspace Name:</span> {{ entity.name }}</label>
          </div>
          <div class="form-group">
            <label class="form-label"><span class="bold">Issuer DID:</span> {{ entity.did }}</label>
          </div>
          <div class="form-group">
            <label class="form-label"><span class="bold">Responsible Name:</span> {{ entity.responsible.name }}</label>
          </div>
          <div class="form-group">
            <label class="form-label"><span class="bold">Responsible Email:</span> {{entity.responsible.email}}</label>
          </div>
          <!--Here we will put additiona values--->
          <template v-for="(property, index) in entityProperties" :key="index">
            <div v-if="property.htmlControl == 'textarea'" class="form-group text-area-group">
              <label class="form-label"> <span class="bold">{{ property.text }}: </span> {{ property.value }} </label>
            </div>
            <div v-else-if="property.htmlControl == 'select'" class="form-group">
              <label class="form-label"> <span class="bold">{{ property.text }}: </span> {{ fnSelectText(property.value) }} </label>
            </div>
            <div v-else-if="property.htmlControl == 'tag-control'" class="form-group">
              <label class="form-label"> <span class="bold">{{ property.text }}: </span> {{ fnTagText(property.value) }} </label>
            </div>
            <div v-else class="form-group">
              <label class="form-label"> <span class="bold">{{ property.text }}: </span> {{ property.value }} </label>
            </div>
          </template>
          <div class="form-group text-area-group">
            <button v-if="entity.policyId" @click.prevent="fnOpenPolicyAgreement" class="action-btn half" ref="btnEditPolicy">
              View Policy Agreement
            </button>
          </div>
        </div>
        <button type="button" class="secondary-btn" @click="fnClose">Close</button>
      </div>
    </div>
  </div>
</template>

<script>
  import { arrayHasValue } from "@/utils/Utils.js";
  import Constants from "@/utils/Constants.js";

  export default {
    name: "DataspaceReadOnlyComponent",
    emits: ["onError", "onClose"],
    components: {
    },
    props: {
      dataspace: Object,
      isOpen: Boolean,
      currentUser: Object
    },
    data() {
      return {
        entity: {
          id: undefined,
          name: undefined,
          did: undefined,
          responsible: {
            name: undefined,
            email: undefined
          },
          properties: undefined
        },
        entityProperties: [],
        visible: false,
      }
    },
    created() {
      console.log("Dataspace Read Only Components: Created");
    },
    watch: {
      isOpen: function (val) {
        console.log("watch - isOpen - val: ", val);
        if (val == true) {
          this.entity = this.dataspace;
          console.log("this.dataspace: ", this.dataspace);
          this.fnLoadCustomProperties();
        }
        this.visible = val;
      },
      dataspace: function (val) {
        this.entity = val;
      }
    },
    methods: {
      fnLoadCustomProperties() {
        this.entityProperties = [];
        // Load custom properties for entity.
        this.$axios.doGet(this.$apiBase + '/configuration/entity/dataspaces')
          .then(response => {
            console.log("Response: ", response);

            if (response && arrayHasValue(response.additionalProperties)) {

              this.entityProperties = response.additionalProperties.sort((a, b) => (a.orderIndex ?? 0) - (b.orderIndex ?? 0));

              this.entity.properties = this.entity.properties || {};
              this.entityProperties.forEach((property, index) => {
                this.entityProperties[index]["value"] = this.entity.properties[property.name] ?? "";
              });
              console.log("Entity Properties: ", this.entityProperties);
            }
          })
          .catch(error => {
            //this.fnShowToast("Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
            this.$emit("onError", "Unexpected error.", "Error when getting 'dataspace' configuration.", Constants.ToastValues.DANGER);
            console.error(error);
          });
      },
      fnClose() {
        this.$emit('onClose');
      },
      fnSelectText(value){
        if (value)
        {
          return value["text"];
        }
        return "";
      },
      fnTagText(value){
        if (arrayHasValue(value))
        {
          return value.join(", ");
        }
        return "";
      }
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
    width: 90%;
    max-width: 500px;
    border-radius: 12px;
    padding: 2rem;
    position: relative;
    max-height: 80%;
    overflow-y: auto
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

  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.5rem;
  }

  .form-group {
    margin-bottom: 0.5rem;
  }

  .text-area-group {
    grid-column: span 2;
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

  .link {
    cursor: pointer;
  }

    .link:hover {
      border-bottom: solid 1px;
    }
  .action-btn {
    background-color: var(--inactive-gray);
  }
    .action-btn:hover {
      background-color: var(--inactive-gray);
      filter: brightness(95%);
    }
</style>
