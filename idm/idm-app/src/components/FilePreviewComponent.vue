<template>
  <component :is="tag" class="file-preview">
    <!--<button @click="$emit('remove', file)" class="close-icon" title="Delete">&times;</button>-->
    <div @click="$emit('remove', file)" class="close-icon" title="Delete">
      <span class="close-text">&times;</span>
    </div>
    <img :src="imageSrc" :alt="file.file.name" :title="file.file.name" />
    <span class="status-indicator loading-indicator" v-show="file.status == 'loading'">In Progress...</span>
    <span class="status-indicator success-indicator" v-show="file.status == true">Uploaded</span>
    <span class="status-indicator failure-indicator" v-show="file.status == false">Error</span>
    <span class="file-name">{{ file.file.name }}</span>
  </component>
</template>

<script>
  import { getFileIcon } from "@/utils/Helpers.js";

  export default {
    name: 'FilePreviewComponent',
    emits: ['remove'],
    props: {
      file: { type: Object, required: true },
      tag: { type: String, default: 'li' },
    },
    data() {
      return {
        imageSrc: undefined
      };
    },
    watch: {
      file: {
        handler(newFile) {
          //console.log("FilePreviewComponent - file changed: ", newFile);
          this.imageSrc = getFileIcon(newFile.file.name, newFile.url);
        },
        immediate: true,
      },
    },
  }

</script>

<style scoped>
  .file-preview {
    width: 20%;
    margin: 1rem 2.5%;
    position: relative;
    aspect-ratio: 1/1;
    overflow: hidden;
    border: solid 1px #ddd;
  }

  img {
    /*object-fit: cover;
    border: solid 1px #ddd;*/
    width: 75%;
    height: 75%;
    display: block;
    margin-left: auto;
    margin-right: auto;
  }

  .close-icon, .status-indicator {
    --size: 20px;
    position: absolute;
    line-height: var(--size);
    height: var(--size);
    border-radius: var(--size);
    box-shadow: 0 0 5px currentColor;
    right: 0.25rem;
    appearance: none;
    border: 0;
    padding: 0;
  }

  .close-icon {
    width: var(--size);
    font-size: var(--size);
    background: var(--primary-color);
    color: #fff;
    top: 0.25rem;
    cursor: pointer;
  }

    .close-icon:hover {
      filter: brightness(115%);
    }
  .close-text {
    display: block;
    margin-left: 0.19rem;
    margin-top: -0.15rem;
  }
  
  .status-indicator {
    font-size: calc(0.75 * var(--size));
    bottom: 2.35rem;
    padding: 0 10px;
  }

  .loading-indicator {
    animation: pulse 1.5s linear 0s infinite;
    color: #000;
  }

  .success-indicator {
    background: #6c6;
    color: #040;
  }

  .failure-indicator {
    background: #933;
    color: #fff;
  }

  .file-name {
    font-size: small;
    word-wrap: break-word;
    line-height: 16px;
    display: block;
    margin: 0.125rem 0.25rem 0.25rem 0.25rem;
    border-top: solid 1px #ddd;
  }

  @keyframes pulse {
    0% {
      background: #fff;
    }

    50% {
      background: #ddd;
    }

    100% {
      background: #fff;
    }
  }
</style>
