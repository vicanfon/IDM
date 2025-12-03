<template>
  <span v-if="show" class="loader" :class="size"></span>
</template>
<script>

  export default {
    name: "LoadingComponent",
    props: {
      show: {
        type: Boolean,
        default: false
      },
      size: {
        type: String,
        default: "small"
      }
    },
    methods: { }
  };
</script>

<style scoped>
  .loader {
    border: 4px solid #ddd;
    border-top-color: var(--primary-color);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    display: inline-block;
    margin-right: 1rem;
  }

  .loader.small {
    width: 20px;
    height: 20px;
  }

    .loader.medium {
      width: 40px;
      height: 40px;
    }

    .loader.big {
      width: 80px;
      height: 80px;
    }

    .loader.huge {
      width: 120px;
      height: 120px;
    }

  @keyframes spin {
    from {
      transform: rotate(0deg);
    }

    to {
      transform: rotate(360deg);
    }
  }

</style>

