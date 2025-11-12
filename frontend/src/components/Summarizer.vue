<template>
  <div>
    <h1>YouTube Video Summarizer</h1>
    <input v-model="videoUrl" placeholder="Enter YouTube URL" />
    <button @click="summarize">Summarize</button>
    <div v-if="summary">
      <h2>Summary</h2>
      <p>{{ summary }}</p>
    </div>
    <div v-if="error">
      <h2>Error</h2>
      <p>{{ error }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const videoUrl = ref('');
const summary = ref('');
const error = ref('');

const summarize = async () => {
  summary.value = '';
  error.value = '';
  try {
    const response = await axios.post('http://localhost:8000/summarize/', {
      url: videoUrl.value,
    });
    summary.value = response.data.summary;
  } catch (e) {
    error.value = e.response ? e.response.data.detail : e.message;
  }
};
</script>
