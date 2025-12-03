<template>
  <div v-if="visible" class="modal-overlay">
    <div class="modal-content max-width-800">
      <div class="modal-header">
        <h3>Upload documents</h3>
        <button @click="fnClose" class="close-btn">&times;</button>
      </div>
      <div class="modal-body">
        <drop-zone-component class="drop-area" @files-dropped="fnAddFiles" #default="{ dropZoneActive }">
          <label for="file-input">
            <span v-if="dropZoneActive">
              <span class="big">Drop Them Here</span>
              <span class="smaller"> to add them</span>
            </span>
            <span v-else>
              <span class="big">Drag Your Files Here</span><span class="smaller">or <strong><em>click here</em></strong>  to select files</span>
            </span>
            <input type="file" id="file-input" multiple @change="fnInputChange" />
          </label>
          <ul class="image-list" v-show="files.length">
            <file-preview-component v-for="file of files" :key="file.id" :file="file" tag="li" @remove="fnRemoveFile" />
          </ul>
        </drop-zone-component>
        <button @click.prevent="fnUploadFiles(files)" class="action-btn fit-content">Upload</button>
      </div>
    </div>
  </div>
</template>

<script type="text/javascript">
  // Components
  import DropZoneComponent from '@/components/DropZoneComponent.vue';
  import FilePreviewComponent from '@/components/FilePreviewComponent.vue';

  // File Management
  import useFileList from '@/utils/FileList.js';
  const { files, addFiles, removeFile } = useFileList();

  import Constants from '@/utils/Constants.js';
  // Uploader
  import createUploader from '@/utils/FileUploader.js';
  const { uploadFiles } = createUploader();

  export default {
    name: 'FileUploaderComponent',
    emits: ['onClose', 'onUploaded', 'onError'],
    components: {
      DropZoneComponent,
      FilePreviewComponent
    },
    props: {
      isOpen: Boolean,
      dataspaceId: {
        type: String,
        default: ""
      }
    },
    data() {
      return {
        files: files, // bind to the reactive file list
        visible: false,
      }
    },
    watch: {
      isOpen: function (val) {
        console.log("watch - isOpen - val: ", val);
        this.visible = val;
      }
    },
    methods: {
      fnInputChange(e) {
        addFiles(e.target.files);
        e.target.value = null; // reset so that selecting the same file again will still cause it to fire this change
      },
      fnRemoveFile(file) {
        removeFile(file);
      },
      fnUploadFiles(file) {
        var url = `${this.$apiBase}/upload-files/upload/${this.dataspaceId}`;
        uploadFiles(file, url).then(() => {
          this.$emit('onUploaded'); 
          this.files=[];
        }).catch((error) => {
          console.error(error);
          this.$emit('onError', "Unexpected error.", "Error when uploading documents.", Constants.ToastValues.DANGER);
        });
      },
      fnAddFiles(file) {
        addFiles(file);
      },
      fnClose() {
        this.$emit('onClose');
        this.files=[];
      },
    },
  }
</script>

<style scoped>

  .drop-area {
    width: 100%;
    max-width: 800px;
    margin: 0 auto;
    padding: 1rem;
    background: #ffffff55;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
    transition: .2s ease;
    margin-bottom: 1rem;
  }

  .drop-area:hover {
    /*&[data-active=true]*/
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.5);
    background: #ffffffcc;
  }

  label {
    cursor: pointer;
    display: block;
    border: dashed 2px var(--border-color);
    padding: 0.5rem;
  }

  span {
    display: block;
  }

  input[type=file]:not(:focus-visible) {
    /* Visually Hidden Styles taken from Bootstrap 5 position: absolute !important;*/
    width: 1px !important;
    height: 1px !important;
    padding: 0 !important;
    margin: -1px !important;
    overflow: hidden !important;
    clip: rect(0, 0, 0, 0) !important;
    white-space: nowrap !important;
    border: 0 !important;
  }

  .big {
    font-size: 36px;
  }

  .smaller {
    font-size: 16px;
  }

  .image-list {
    display: flex;
    list-style: none;
    flex-wrap: wrap;
    padding: 0;
  }

  .upload-button {
    display: block;
    appearance: none;
    border: 0;
    border-radius: 50px;
    padding: 0.75rem 3rem;
    margin: 1rem auto;
    font-size: 1.25rem;
    font-weight: bold;
    background: #369;
    color: #fff;
    text-transform: uppercase;
  }

  button {
    cursor: pointer;
  }
</style>