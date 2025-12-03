<template>
  <div class="tag-input" :class="{ 'with-count': showCount, 'input-focus': inputFocus }" ref="tagComponent">
    <input v-model="newTag" type="text" :list="id" ref="inputText"
           autocomplete="off"
           @keydown.prevent.enter="fnEnter(newTag)"
           @keydown.prevent.tab="fnFocusNext"
           @keydown.prevent.esc="fnEscape"
           @input="fnLoadSuggestion"
           @focus="fnFocus"
           @blur="fnInputBlur"
           class="input-class"
           @keyup.down="fnArrowDown"
           @keyup.up="fnArrowUp" />
    <div v-if="suggest.isLoading" class="loader"></div>
    <div v-if="tagsLoading" class="loader"></div>
    <ul v-if="suggest.isOpen && options.length > 0" class="autocomplete-results" ref="ulList">
      <li v-for="(result, i) in options" :key="i" @click="fnSetResult(result)"
          class="autocomplete-result" :class="{ 'is-active': i === suggest.arrowCounter }">
        {{ result }}
      </li>
    </ul>
    <ul class="tags">
      <li v-for="(tag, index) in tags"
          :key="tag"
          class="tag"
          :class="{ duplicate: tag === duplicate }">
        <span class="item-tag">{{ tag }}</span>
        <button class="delete" @click="fnRemoveTag(index, tag)">x</button>
      </li>
    </ul>
    <div v-if="showCount" class="count">
      <span>{{ tags.length }}</span> tags
    </div>
  </div>
</template>

<script>
  import { arrayHasValue, stringHasValue, capitalizeFirstLetter } from '@/utils/Utils';

  export default {
    name: "TagInputComponent",
    emits: ["update:modelValue", "onError", "onFocusNext"],
    props: {
      name: { type: String, default: "" },
      modelValue: { type: [Array, String], default: () => [] },
      optionsArray: { type: [Array, Boolean], default: false },
      allowCustom: { type: Boolean, default: true },
      showCount: { type: Boolean, default: false },
      inputClass: { type: String, default: "" },
      suggestion: {
        type: Object,
        default: () => {
          return {
            input: false,
            limit: 10,
            async: false,
            urlGet: undefined,
            urlUpdate: undefined,
            arrayProperty: undefined
          };
        }
      },
      tagsLoading: { type: Boolean, default: false },
    },
    data() {
      return {
        tags: arrayHasValue(this.modelValue) ? this.modelValue : [],
        newTag: "",
        id: Math.random().toString(36).substring(7),
        duplicate: null,
        inputFocus: false,
        suggest: {
          isOpen: false,
          results: [],
          isLoading: false,
          arrowCounter: -1
        },
        options: [],
        timeoutId: undefined
      }
    },
    watch: {
      tags: {
        immediate: true,
        handler() {
          // emit value on tags change
          this.$emit("update:modelValue", this.tags);
        },
        deep: true
      },
      optionsArray: {
        immediate: true,
        handler(val) {
          // actually compare them
          this.options = val;
          //console.log("Setting optionsArray:", val);
        }
      },
      tagsLoading: {
        immediate: true,
        handler(val) {
          // actually compare them
          if (val === false) {
            this.options = this.optionsArray;
          }
        }
      },
    },
    computed: {
      availableOptions() {
        if (!this.options) return false;
        return this.options.filter((option) => !this.tags.includes(option));
      }
    },
    mounted() {
      console.log("Mounted - TagInputComponent");
      document.addEventListener('click', this.handleClickOutside)
    },
    unmounted() {
      console.log("UnMounted - TagInputComponent");
      document.removeEventListener('click', this.handleClickOutside)
    },
    methods: {
      fnEscape() {
        this.fnClean();
      },
      fnEnter(tag) {
        if (this.suggest.arrowCounter >= 0) {
          tag = this.options[this.suggest.arrowCounter];
          this.suggest.isOpen = false;
          this.suggest.arrowCounter = -1;
        }
        
        this.fnAddTag(tag);
      },
      fnAddTag(tag) {
        tag = tag.trim();
        if (!stringHasValue(tag)) return; // prevent empty tag
        // only allow predefined tags when allowCustom is false
        if (!this.allowCustom && !this.options.includes(tag)) return;
        tag = capitalizeFirstLetter(tag);
        // return early if duplicate
        for (var i = 0; i < this.tags.length; i++) {
          if (this.tags[i].toLowerCase() == tag.toLowerCase()) {
            this.fnHandleDuplicate(this.tags[i]);
            return;
          }
        }
        this.tags.push(tag);

        this.fnClean();

        this.fnUpdateTag(tag, 1);
        this.fnFocus();
      },
      fnRemoveTag(index, tag) {
        this.fnUpdateTag(tag, -1);
        this.tags.splice(index, 1);
        this.fnFocus();
      },
      // handling duplicates
      fnHandleDuplicate(tag) {
        this.duplicate = tag;
        setTimeout(() => (this.duplicate = null), 1000);
        this.newTag = "";
      },
      fnSetResult(result) {
        console.log("fnSetResult - ", result);
        this.newTag = result;
        this.fnAddTag(result);
        this.$refs.inputText.focus();
      },
      fnArrowDown() {
        if (arrayHasValue(this.options) && this.suggest.arrowCounter < this.options.length-1) {
          this.suggest.arrowCounter = this.suggest.arrowCounter + 1;

          if (this.$refs["ulList"] != undefined && this.$refs.ulList["children"] != undefined) {
            this.$refs.ulList.children[this.suggest.arrowCounter].scrollIntoView({
              behavior: 'smooth', // Smooth scrolling animation
              block: 'nearest',   // Scroll to the nearest edge of the viewport
              inline: 'nearest'   // Align horizontally to the nearest edge
            });
          }
        }
      },
      fnArrowUp() {
        if (arrayHasValue(this.options) && this.suggest.arrowCounter > 0) {
          this.suggest.arrowCounter = this.suggest.arrowCounter - 1;

          if (this.$refs["ulList"] != undefined && this.$refs.ulList["children"] != undefined) {
            this.$refs.ulList.children[this.suggest.arrowCounter].scrollIntoView({
              behavior: 'smooth', // Smooth scrolling animation
              block: 'center',   // Scroll to the nearest edge of the viewport
              inline: 'nearest'   // Align horizontally to the nearest edge
            });
          }
        }
      },
      fnLoadSuggestion() {
        if (this.suggestion.input) {

          if (stringHasValue(this.suggestion.urlGet)) {
            
            clearTimeout(this.timeoutId); // Clear previous timeout
            this.timeoutId = setTimeout(() => {
              if (stringHasValue(this.newTag)) {
                this.suggest.isLoading = true;

                this.$axios.doGet(`${this.$apiBase}${this.suggestion.urlGet}/${this.suggestion.limit}/${this.newTag}`)
                  .then(response => {

                    this.options = [];
                    if (response) {
                      var array = [];

                      if (stringHasValue(this.suggestion.arrayProperty)) {
                        if (response[this.suggestion.arrayProperty] && arrayHasValue(response[this.suggestion.arrayProperty])) {
                          array = response[this.suggestion.arrayProperty];
                        }
                      }
                      else if (arrayHasValue(response)) {
                        array = response;
                      }
                      this.options = array.filter((option) => !this.tags.includes(option));
                    }
                    this.suggest.isLoading = false;

                    if (this.options.length > 0) {
                      this.suggest.arrowCounter = -1;
                      this.suggest.isOpen = true;
                    }
                  })
                  .catch(error => {
                    this.$emit("onError", "Unexpected error.", "Error when loading Tags.");
                    console.error(error);
                    this.suggest.isLoading = false;
                  });
              }
            }, 300);
          }
          else { 
            // Reloading options.
            this.options = this.optionsArray.filter((item) => !this.tags.includes(item) && item.toLowerCase().startsWith(this.newTag.toLowerCase()));

            if (this.options.length > 0) {
              this.suggest.arrowCounter = -1;
              this.suggest.isOpen = true;
            }
          }
         
        }
      },
      fnUpdateTag(tag, quantity) {
        if (stringHasValue(this.suggestion.urlUpdate)) {

          this.$axios.doGet(`${this.$apiBase}${this.suggestion.urlUpdate}/${tag}/${quantity}`)
            .then(response => {
              console.log("Tag Updated.", response);
            })
            .catch(error => {
              console.error(error);
            });
        }
      },
      fnClean() {
        this.suggest.isOpen = false;
        this.suggest.arrowCounter = -1;
        this.newTag = "";
        this.options = [];
      },
      handleClickOutside(event) {
        if (!this.$el.contains(event.target)) {
          this.fnClean();
        }
      },
      fnInputBlur() {
        this.inputFocus = false;
      },
      fnFocusNext() {
        this.fnClean();
        this.$refs.inputText.blur();
        this.$emit("onFocusNext")
      },
      fnFocus() {
        this.inputFocus = true;
        this.fnLoadSuggestion();
      }
    },
  };
</script>
<style scoped>
  .autocomplete-results {
    padding: 0;
    margin: 0;
    border: 1px solid #eeeeee;
    height: 120px;
    min-height: 1em;
    max-height: 6em;
    overflow: auto;
    width: 100%;
  }

  .autocomplete-result {
    list-style: none;
    text-align: left;
    padding: 4px 2px;
    cursor: pointer;
  }

    .autocomplete-result.is-active,
    .autocomplete-result:hover {
      background-color: #4aae9b;
      color: white;
    }

  .tag-input {
    position: relative;
    padding: 0.8rem;
    width: 100%;
    border: 2px solid #e0e0e0;
    border-radius: 6px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
  }

  ul {
    list-style: none;
    display: inline-block;
    margin: 0;
    padding: 0;
    left: 10px;
  }

  .tag {
    background: var(--primary-color);
    padding: 0.25rem;
    margin-top: 0.5rem;
    margin-right: 5px;
    border-radius: 4px;
    color: white;
    white-space: nowrap;
    transition: 0.1s ease background;
    display: inline-block;
  }

  .item-tag {
    display: inline-block;
  }

  .delete {
    color: white;
    background: none;
    outline: none;
    border: none;
    cursor: pointer;
    display: inline-block;
    margin-left: 0.5rem;
  }

  .input-class {
    width: 100%;
    border: 0;
    padding: 0;
    margin: 0;
    box-shadow: 0 0 0 3px rgba(224, 224, 224, 0.3);
    border-radius: 2px;
    padding:0.25rem
  }

    .input-class:focus {
      outline: none;
      border-color: var(--secondary-color);
      box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.3);
    }

  .input-focus {
    outline: none;
    border-color: var(--secondary-color);
    box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.1);
  }

  @keyframes shake {
    10%, 90% {
      transform: scale(0.9) translate3d(-1px, 0, 0);
    }

    20%, 80% {
      transform: scale(0.9) translate3d(2px, 0, 0);
    }

    30%, 50%, 70% {
      transform: scale(0.9) translate3d(-4px, 0, 0);
    }

    40%, 60% {
      transform: scale(0.9) translate3d(4px, 0, 0);
    }
  }

  .tag.duplicate {
    background: rgb(235, 27, 27);
    animation: shake 1s;
  }

  .count {
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    right: 10px;
    display: block;
    font-size: 0.8rem;
    white-space: nowrap;
  }

    .count span {
      background: #eee;
      padding: 2px;
      border-radius: 2px;
    }

  .with-count input {
    padding-right: 60px;
  }

  .with-count ul {
    max-width: 60%;
  }

  .loader {
    width: 20px;
    height: 20px;
    border: 4px solid #ddd;
    border-top-color: var(--primary-color);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    position: absolute;
    right: 0;
    margin-top: -1.35rem;
    display: block;
    margin-right: 1rem;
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
