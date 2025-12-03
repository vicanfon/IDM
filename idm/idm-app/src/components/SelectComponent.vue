<template>
  <select v-model="selected.value" :class="selectClass"  @change="fnChange" ref="cboSelect">
    <option value="" >---- Select one ---- </option>
    <option v-for="item in itemList" :key="item.value" :value="item.value">
      {{item.text}}
    </option>
</select>
</template>
<script>
  import { arrayHasValue, stringHasValue } from '@/utils/Utils';

  export default {
    props: {
      catalogUrl: String,
      arrayProperty: String,
      itemsArray: Array,
      modelValue: {
        type: [Object, String], default: () => { return {value: undefined, text: undefined}; } },
      optionValue: {
        type: String,
        default: "value"
      },
      optionText: {
        type: String,
        default: "text"
      },
      selectClass: {
        type: String,
        default: ""
      },
    },
    emits: ["update:modelValue", "onError"],
    data() {
      return {
        itemList: [],
        selected: this.fnSetModelValue(this.modelValue),
      }
    },
    watch: {
      selected: {
        immediate: true,
        handler(value) {
          // emit value on tags change
          this.$emit("update:modelValue", value);
        },
        deep: true
      },
      itemsArray: {
        immediate: true,
        handler(array) {
          // emit value on tags change
          this.items = array;
        },
        deep: true
      },
      catalogUrl: {
        immediate: true,
        handler(url) {
          // emit value on tags change
          this.fnLoadCatalogs(url);
        }
      }
    },
    methods: {
      fnSetModelValue(value)
      {
        //console.log("set modelValue - ", value);
        if (stringHasValue(value["value"])) {
          return value;
        }
        else {
          return { "value": value, "text": "" };
        }
      },
      fnLoadCatalogs(url) {
        if (stringHasValue(url)) {
          this.$axios.doGet(this.$apiBase+url)
            .then(response => {
              this.itemList = [];
              
              if (response) {
                var array = [];

                if (stringHasValue(this.arrayProperty)) {
                  if (response[this.arrayProperty] && arrayHasValue(response[this.arrayProperty])) {
                    array = response[this.arrayProperty];
                  }
                }
                else {
                  if (arrayHasValue(response)) {
                    array = response;
                  }
                }
                array.sort((a, b) => a[this.optionText] > b[this.optionText] ? 1 : -1).forEach((item) => {
                  this.itemList.push({ text: item[this.optionText], value: item[this.optionValue] });
                });
              
                this.selected = this.modelValue;
              }
            })
            .catch(error => {
              this.$emit("onError", "Unexpected error.", "Error when loading Catalogs.");
              console.error(error);
            });
        }
      },
      fnChange() {
        this.selected["text"] = this.$refs.cboSelect[this.$refs.cboSelect.selectedIndex].text;
        //console.log(this.selected["text"]);
      },
    }
  };
</script>
<style scoped>
  /*
  .first-option {
    background-color: var(--inactive-gray)
  }
  .first-option:hover {
    background-color: var(--inactive-gray)
  }
  .select-option:hover {
    background-color: var(--item-hover);
  }*/

</style>

