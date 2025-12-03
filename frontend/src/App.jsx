import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Navbar from './components/Navbar'
import Login from './pages/Login'
import Register from './pages/Register'
import FoodList from './pages/FoodList'
import FoodDetail from './pages/FoodDetail'
import MyFavorites from './pages/MyFavorites'
import Recommend from './pages/Recommend'

function App() {
  return (
    <BrowserRouter>
      <div style={{ minHeight: '100vh', background: '#f3f4f6' }}>
        <Navbar />
        <Routes>
          <Route path="/" element={<Navigate to="/recommend" />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/foods" element={<FoodList />} />
          <Route path="/categories" element={<FoodList />} />
          <Route path="/food/:id" element={<FoodDetail />} />
          <Route path="/favorites" element={<MyFavorites />} />
          <Route path="/recommend" element={<Recommend />} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App
