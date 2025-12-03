<template>
  <!-- add `data-active` and the event listeners -->
  <div :data-active="active"
       @dragenter.prevent="fnSetActive"
       @dragover.prevent="fnSetActive"
       @dragleave.prevent="fnSetInactive"
       @drop.prevent="fnDrop">
      <slot :dropZoneActive="active"></slot>
    </div>
</template>
<script>
  const events = ['dragenter', 'dragover', 'dragleave', 'drop'];

  export default {
    name: 'DropZoneComponent',
    emits: ['files-dropped'],
    props: { },
    data() {
      return {
        active: false,
        inActiveTimeout: undefined
      }
    },
    mounted() {
      events.forEach((eventName) => {
        document.body.addEventListener(eventName, this.fnPreventDefaults);
      });
    },
    unmounted() {
      events.forEach((eventName) => {
        document.body.removeEventListener(eventName, this.fnPreventDefaults);
      });
    },
    methods: { 
      fnDrop(e) {
        this.fnSetInactive(); // add this line too
        this.$emit('files-dropped', [...e.dataTransfer.files]);
      },
      fnPreventDefaults(e) {
        e.preventDefault();
      },
      fnSetActive() {
        this.active = true;
        clearTimeout(this.inActiveTimeout); // clear the timeout
      },
      fnSetInactive() {
        this.inActiveTimeout = setTimeout(() => { this.active = false; }, 50);
      }
    }
  }
</script>
