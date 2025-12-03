<template>
  <li class="dataspace-card"
      @click="fnOpen(dataspace)">
    <div class="card-header">
      <h3 class="dataspace-name">{{ dataspace.name }}</h3>
    </div>
    <p class="ds2-id">{{ fnGetSelectProperty(dataspace, 'industrialSector') }}</p> <!-- Get Industrial Sector -->
    <p class="dataspace-did">{{ fnGetTags(dataspace, 3) }}</p>
    <p class="dataspace-did">👥 {{ dataspace.members }} Members.</p>
  </li>
</template>

<script>
  import { arrayHasValue } from "@/utils/Utils.js";

  export default {
    name: "DataspaceCardComponent",
    emits: ["onOpen"],
    components: {
    },
    props: {
      dataspace: Object,
    },
    data() {
      return {
        
      }
    },
    created() {
      console.log("Dataspace Read Only Components: Created");
    },
    methods: {
      fnOpen() {
        this.$emit('onOpen', this.dataspace);
      },
      fnGetSelectProperty(dataspace, property) {
        var result = "";
        if (dataspace["properties"] && dataspace["properties"][property]) {
          result = dataspace["properties"][property]["text"] ?? dataspace["properties"][property];
        }
        return result;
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
    }
  };
</script>
<style scoped>
  
</style>
