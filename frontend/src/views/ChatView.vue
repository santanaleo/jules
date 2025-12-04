<template>
  <div class="chat-container">
    <h1>Gemini File Search Chatbot</h1>

    <div class="upload-section">
      <input type="file" @change="handleFileUpload" />
      <button @click="uploadFile" :disabled="!selectedFile || isUploading">
        {{ isUploading ? 'Uploading...' : 'Upload File' }}
      </button>
      <span v-if="uploadedFileName" class="success-msg">File uploaded: {{ uploadedFileName }}</span>
    </div>

    <div class="chat-window">
      <div v-for="(msg, index) in chatHistory" :key="index" :class="['message', msg.role]">
        <strong>{{ msg.role === 'user' ? 'You' : 'Gemini' }}:</strong>
        <p>{{ msg.content }}</p>
      </div>
      <div v-if="isLoading" class="message system">Gemini is thinking...</div>
    </div>

    <div class="input-area">
      <textarea v-model="userMessage" @keyup.enter="sendMessage" placeholder="Ask something about the file..."></textarea>
      <button @click="sendMessage" :disabled="!userMessage || isLoading">Send</button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const selectedFile = ref(null);
const uploadedFileName = ref(''); // Display name
const uploadedFileId = ref(null); // Gemini ID
const isUploading = ref(false);

const userMessage = ref('');
const chatHistory = ref([]);
const isLoading = ref(false);

// Assuming backend runs on localhost:8000
const API_URL = 'http://localhost:8000';

const handleFileUpload = (event) => {
  selectedFile.value = event.target.files[0];
};

const uploadFile = async () => {
  if (!selectedFile.value) return;

  isUploading.value = true;
  const formData = new FormData();
  formData.append('file', selectedFile.value);

  try {
    const response = await axios.post(`${API_URL}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });
    uploadedFileId.value = response.data.filename;
    uploadedFileName.value = response.data.display_name;
    chatHistory.value.push({ role: 'system', content: `File '${response.data.display_name}' uploaded successfully.` });
  } catch (error) {
    console.error('Upload failed:', error);
    chatHistory.value.push({ role: 'system', content: 'File upload failed.' });
  } finally {
    isUploading.value = false;
  }
};

const sendMessage = async () => {
  if (!userMessage.value.trim()) return;

  const message = userMessage.value;
  chatHistory.value.push({ role: 'user', content: message });
  userMessage.value = '';
  isLoading.value = true;

  const formData = new FormData();
  formData.append('message', message);
  if (uploadedFileId.value) {
    formData.append('file_name', uploadedFileId.value);
  }

  try {
    const response = await axios.post(`${API_URL}/chat`, formData);
    chatHistory.value.push({ role: 'model', content: response.data.response });
  } catch (error) {
    console.error('Chat failed:', error);
    chatHistory.value.push({ role: 'system', content: 'Error communicating with Gemini.' });
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
.chat-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  height: 80vh;
}

.upload-section {
  margin-bottom: 20px;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
}

.chat-window {
  flex: 1;
  border: 1px solid #ddd;
  padding: 20px;
  overflow-y: auto;
  margin-bottom: 20px;
  background: #f9f9f9;
  border-radius: 5px;
}

.message {
  margin-bottom: 10px;
  padding: 10px;
  border-radius: 5px;
}

.message.user {
  background-color: #e3f2fd;
  align-self: flex-end;
}

.message.model {
  background-color: #f1f8e9;
  align-self: flex-start;
}

.message.system {
  font-style: italic;
  color: #888;
}

.input-area {
  display: flex;
  gap: 10px;
}

textarea {
  flex: 1;
  padding: 10px;
  border-radius: 5px;
  border: 1px solid #ccc;
  resize: none;
  height: 50px;
}

button {
  padding: 0 20px;
  background-color: #007bff;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.success-msg {
  color: green;
  margin-left: 10px;
}
</style>
