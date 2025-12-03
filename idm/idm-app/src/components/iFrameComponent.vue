<template>
  <div v-if="visible" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3 v-if="edit==true">Create Policy Agreement</h3>
        <h3 v-else>Existing Policy Agreement</h3>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <div v-if="edited==true" class="textarea-class">
          <textarea v-if="edit==true" class="form-input" v-model="editPolicy"></textarea>
          <pre v-else>{{ policy }}</pre>
        </div>
        <iframe v-else class="iframe-class"
                :src="url"
                :title="title"
                frameborder="1">
        </iframe>
        <div class="margin-bottom-1rem">
          <!--<button v-if="edit==true" @click="edit=false" class="secondary-btn fit-content">Cancel</button>-->
          <button @click="fnClose" class="secondary-btn fit-content">Close</button>
          <button v-if="edit==true" @click="fnSavePolicy" class="action-btn fit-content margin-left-1rem">Save Policy</button>
          <button v-else @click="fnEditPolicy" class="action-btn fit-content margin-left-1rem">Create Policy</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>

  export default {
    name: "iFrameComponent",
    emits: ["onError", "onClose"],
    components: {

    },
    props: {
      title: String,
      isOpen: Boolean,
      url: String,
      modelValue: { type: Object }
    },
    data() {
      return {
        visible: false,
        policy: this.modelValue,
        editPolicy: "",
        edit: false,
        edited: false
      }
    },
    created() {
      console.log("iFrameComponent: Created");
    },
    watch: {
      isOpen: function (val) {
        console.log("watch - isOpen - val: ", val);
        if (val == true) {
          //this.entity = this.dataspaceAgreement;
        }
        this.visible = val;
      },
      modelValue: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.policy = value;
        },
        deep: true
      }
    },
    methods: {
      fnClose() {
        this.$emit('onClose');
      },
      fnEditPolicy(){
        this.editPolicy = JSON.stringify(this.modelValue, undefined, 4);
        this.edit = true;
        this.edited = true;
      },
      fnSavePolicy(){
        this.edit=false;
        this.policy = JSON.parse(this.editPolicy);
        this.$emit("update:modelValue", this.policy);
        this.fnClose();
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
    height: 80%;
    /*max-width: 1024px;*/
    min-height: 600px;
    border-radius: 12px;
    padding: 2rem;
    position: relative;
    overflow-y: auto;
  }
  .modal-body {
    height: 80%;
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

  .textarea-class {
    width: 100%;
    height: 100%;
    border: 1px solid var(--border-color);
    overflow: auto;
    margin-bottom: 1rem;
  }

  .margin-bottom-1rem {
    margin-bottom: 1rem;
  }

  .form-input {
    height: 99%;
  }
</style>
