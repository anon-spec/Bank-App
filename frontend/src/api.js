import axios from 'axios'

const api = axios.create({
    baseURL: "http://localhost:8000",
    dataURL: "backend/data/database.py"
})

// Export the instance
export default api;