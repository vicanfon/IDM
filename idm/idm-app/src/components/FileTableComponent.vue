<template>
  <h4 v-if="showTitle">Dataspace Documents</h4>
  <table class="data-table">
    <thead v-if="!hideColumns">
      <tr>
        <th class="text-align-center">Public</th>
        <th>Name</th>
        <th class="text-align-right">Size</th>
        <th>Last Modified</th>
        <th class="text-align-center">Actions</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="(doc, index) in documentList" :key="index">
        <td v-if="!hideColumns" class="text-align-center" style="vertical-align:middle;">
          <input type="checkbox" v-model="doc.public" disabled />
        </td>
        <td>
          <template v-if="doc['downloading']">
            <loading-component :show="doc['downloading']" size="small" />
            <span>{{ doc.objectName }}</span>
          </template>
          <span v-else  style="display: flex; align-items: center;" >
              <img class="file-icon" @click="fnDownloadFile(index)" :src="fnGetIcon(doc.objectName)" :alt="doc.objectName" title="Download" />
              <span class="link" @click="fnDownloadFile(index)">{{ doc.objectName }}</span>
          </span>
        </td>
        <td v-if="!hideColumns" class="text-align-right"> {{ fnFormatFileSize(doc.size) }} </td>
        <td v-if="!hideColumns"> {{ fnFormatDate(doc.lastModified) }} </td>
        <td v-if="!hideDelete" class="text-align-center" style="position:relative;">
          <i @click.prevent="fnLoadMetadata(doc, index)" class="fa-solid fa-database fa-xl icon-btn" title="Metadata"></i>
          <loading-component v-if="doc['removing']" :show="doc['removing']" size="small" />
          <i v-else @click.prevent="doc['confirmDelete'] = true" class="error-invert fa-solid fa-trash fa-xl"
             title="Delete" :id="'removeDocument'+index"></i>

          <confirm-component :htmlParentId="'removeDocument'+index" :visible="doc['confirmDelete']" :fileName="doc.objectName"
                             message="Delete this document?"
                             @onClose="doc['confirmDelete'] = false"
                             @onCancel="doc['confirmDelete'] = false"
                             @onConfirm="fnRemoveDocument(index)" />
        </td>
      </tr>
    </tbody>
  </table>

  <div v-if="metadata.show" class="modal-overlay">
    <div class="modal-content">
      <div class="modal-header">
        <h3>
          <img class="icon-size-32" :src="fnGetIcon(tagObject.fileName)" :alt="tagObject.fileName" :title="tagObject.fileName" />
          <span class="metadata-title">{{ tagObject.fileName }} - Metadata</span>
        </h3>
        <button @click="fnCloseMetadata" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <loading-component v-if="metadata.loading" :show="metadata.loading" size="small" />
        <template v-else>
          <div class="form-group">
            <label class="form-label"><input v-model="tagObject.public" type="checkbox" class="form-checkbox" /> Public</label>
          </div>
          <div class="form-group">
            <label class="form-label">Name: </label>
            <input v-model="tagObject.name" type="text" class="form-input" @keydown="fnValidateInput" @blur="tagObject.name = fnCleanValue(tagObject.name)" maxlength="256" />
          </div>
          <div class="form-group">
            <label class="form-label">Description</label>
            <input v-model="tagObject.description" type="text" class="form-input" @keydown="fnValidateInput" @blur="tagObject.description = fnCleanValue(tagObject.description)" maxlength="256" />
          </div> 
          <div class="form-group">
            <label class="form-label">Tags</label>
            <tag-component inputClass="form-input" name="tag-component"
                           :modelValue="tagObject.tags" @updateModelValue="tagObject.tags = $event.detail"
                           :allowCustom="true" :suggestion="suggestionData" :apiBase="$apiBase"
                           @evFocusNext="$refs.btnSave.focus()" @evError="fnTagError"></tag-component>

            <!--<tag-input-component inputClass="form-input" name="tag-component"
                                 :allowCustom="true" :suggestion="suggestionData" :apiBase="$apiBase"
                                 v-model="tagObject.tags"
                                 @onFocusNext="$refs.btnSave.focus()" />-->
          </div>
        </template>
        <div class="form-group">
          <button v-if="!metadata.loading" @click.prevent="fnSaveMetadata" class="action-btn half" ref="btnSave">
            Save
          </button>
          <button @click.prevent="fnCloseMetadata" class="secondary-btn half" ref="btnClear">
            Close
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
<script>

  import ConfirmComponent from '@/components/ConfirmComponent.vue';
  import LoadingComponent from '@/components/LoadingComponent.vue';
  //import TagInputComponent from '@/components/TagInputComponent.vue';

  import { arrayHasValue, stringHasValue, valueIsTrue } from "@/utils/Utils.js";
  import { formatFileSize, formatDateToLocale } from "@/utils/Utils.js";
  import { getFileIcon } from "@/utils/Helpers.js";
  import { checkValue, cleanValue } from "@/utils/MinioTags.js";

  import Constants from "@/utils/Constants.js";

  export default {
    name: 'FileTableComponent',
    emits: ["update:modelValue", "onDownload", "onDelete", "onError", "onSaveMetadata"],
    components: {
      ConfirmComponent, LoadingComponent//, TagInputComponent
    },
    props: {
      modelValue: { type: Array, default: () => [] },
      hideDelete: { type: Boolean, defalt: false },
      showTitle: { type: Boolean, defalt: false },
      dataspaceId: { type: String, required: true, default: "" },
      hideColumns: { type: Boolean, defalt: false },
    },
    data() {
      return {
        imageSrc: undefined,
        documentList: arrayHasValue(this.modelValue) ? this.modelValue : [],
        tagObject: this.fnGetDefault(),
        metadata: {
          show: false,
          loading: false,
        },
        suggestionData: {
          input: true,
          limit: 10,
          async: true,
          urlGet: "/tags/list/DATASPACE",
          arrayProperty: null,
          urlUpdate: "/tags/update/DATASPACE"
        },
      };
    },
    watch: {
      documentList: {
        immediate: true,
        handler() {
          // emit value on tags change
          this.$emit("update:modelValue", this.documentList);
        },
        deep: true
      },
    },
    methods: {
      fnGetDefault() {
        return {
          fileName: "",
          name: "",
          description: "",
          public: false,
          tags: []
        };
      },
      fnFormatFileSize(number) {
        return formatFileSize(number);
      },
      fnFormatDate(timestamp) {

        var options = {
          day: "2-digit",
          month: "short",
          year: "numeric",
        };
        return formatDateToLocale(timestamp, options);
      },
      fnGetIcon(fileName) {
        return stringHasValue(fileName) ? getFileIcon(fileName) : "";
      },
      fnDownloadFile(index) {
        this.documentList[index]["downloading"] = true;
        var url = `${this.$apiBase}/upload-files/download/${this.dataspaceId}/${this.documentList[index]["objectName"]}`;
        window.open(url, '_blank', "fullscreen=no,height=100,width=100,location=no,menubar=no,resizable=no,scrollbars=no,status=yes,titlebar=no,toolbar=no");
        this.documentList[index]["downloading"] = false;

        this.$emit("onDownload", "Document Downloading.", `The document <br /> '${this.documentList[index]["objectName"]}' <br /> is being downloaded in a new window.`, Constants.ToastValues.INFO);
      },
      fnRemoveDocument(index) {
        this.documentList[index]["removing"] = true;
        this.documentList[index]['confirmDelete'] = false;

        var entityRemove = {
          dataspaceId: this.dataspaceId,
          objectName: this.documentList[index]["objectName"]
        };

        var url = `${this.$apiBase}/upload-files/remove`;
        this.$axios.doPost(url, entityRemove)
          .then(response => {
            //console.log(response);
            if (response["result"] == true) {
              this.documentList.splice(index, 1);
              this.$emit("onDelete", "Document removed.", "The file has been removed successfully!", Constants.ToastValues.WARNING);
            }
            else {
              this.$emit("onError", "Error removing document.", response["message"], Constants.ToastValues.DANGER);
            }
          })
          .catch(error => {
            console.log(error);
            this.documentList[index]["removing"] = false;
            this.$emit("onError", "Unexpected error.", "Error when removing document.", Constants.ToastValues.DANGER);
          });
      },
      fnLoadMetadata(document, index) {
        
        this.selectedIndex = index;
        this.metadata.show = true;
        this.metadata.loading = true;
        this.tagObject = this.fnGetDefault();

        var url = `${this.$apiBase}/upload-files/get/tags/${this.dataspaceId}/${document.objectName}`;
        this.$axios.doGet(url)
          .then(response => {
            //console.log(response);
           if (response != undefined) {
              //if (document["metadata"] != undefined) {
          
            //var response = document.metadata;
            this.tagObject["fileName"] = document.objectName;
            this.tagObject["description"] = response["description"];
            this.tagObject["name"] = response["name"];
            this.tagObject["public"] = valueIsTrue(response["public"]);

            this.tagObject["tags"] = [];
            if (stringHasValue(response["tags"])) {
              try {
                //console.log(response["tags"].split("-:-"));
                this.tagObject["tags"] = response["tags"].split("-:-");
              }
              catch (error) {
                console.log(error);
              }
            }
          }
          else {
            this.tagObject.fileName = document.objectName;
            this.tagObject.name = document.objectName.indexOf(".") > 1 ? cleanValue(document.objectName.split(".").shift()) : cleanValue(document.objectName);
          }
          this.metadata.loading = false;
        })
        .catch(error => {
          console.log(error);
          this.$emit("onError", "Unexpected error.", "Error getting document metadata.", Constants.ToastValues.DANGER);
          this.metadata.loading = false;
        });
      },
      fnSaveMetadata() {
        // Placeholder for future functionality
        this.metadata.loading = true;

        var url = `${this.$apiBase}/upload-files/update/tags/${this.dataspaceId}`;
        this.$axios.doPost(url, this.tagObject)
          .then(response => {
            //console.log(response);
            if (response["success"] == true) {
              this.$emit("onSaveMetadata", "Document metadata updated.", "The document metadata has been updated successfully.", Constants.ToastValues.INFO);
              this.documentList[this.selectedIndex].public = this.tagObject.public;
              this.fnCloseMetadata();
            }
            else {
              this.$emit("onError", "Error Updating document metadata.", response["message"], Constants.ToastValues.DANGER);
            }
            this.metadata.loading = false;
          })
          .catch(error => {
            console.log(error);
            this.$emit("onError", "Unexpected error.", "Error Updating document metadata.", Constants.ToastValues.DANGER);
            this.metadata.loading = false;
          });
      },
      fnCloseMetadata() {
        this.metadata.show = false;
      },
      fnValidateInput(event) {
        try {

          if (event && stringHasValue(event["key"])) {
            checkValue(event.key);
          }
        }
        catch (error) {
          console.log(error);
          event.preventDefault();
          this.$emit("onError", `Invalid character '${event.key}'.`, error.message, Constants.ToastValues.DANGER);
          return false;
        }
      },
      fnCleanValue(property) {

        console.log(property);
        if (stringHasValue(property)) {
          return cleanValue(property);
        }
        return property;
      },
      fnTagError(message) {
        this.$emit("onError", message.title, message.message, Constants.ToastValues.DANGER);
      }
    }
  }
</script>
<style scoped>
  .error-invert {
    cursor: pointer;
    color: var(--error-bg-color);
    background: white;
  }

  .error-invert:hover {
    filter: brightness(115%)
  }

  .icon-btn {
    color: #3aa876;
    cursor: pointer;
    margin-right: 1rem;
  }

  .icon-btn:hover {
    color: var(--secondary-color);
  }

  .icon-size-32 {
    display: inline;
    width: 32px;
    height: 32px;
  }
  .metadata-title {
    vertical-align: top;
    display: inline;
    margin-left: 0.5rem;
  }
  .file-icon
  {
    margin-right: 0.25rem;
  }
  .link {
    cursor: pointer;
  }
  .link:hover {
    text-decoration: underline;
  }
</style>
