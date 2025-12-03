<template>
  <div id="app">
    <el-container>
      <el-header>
        <el-menu mode="horizontal" :router="true" :default-active="activeMenu">
          <el-menu-item index="/"><span class="logo">🍔 美食推荐</span></el-menu-item>
          <el-menu-item index="/foods">美食列表</el-menu-item>
          <el-menu-item index="/recommend">智能推荐</el-menu-item>
          <div style="flex: 1"></div>
          <el-menu-item index="/login" v-if="!userStore.isLoggedIn">登录</el-menu-item>
          <el-menu-item v-else @click="handleLogout">退出 ({{ userStore.user?.username || '用户' }})</el-menu-item>
        </el-menu>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from './stores/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const activeMenu = computed(() => route.path)

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}
</script>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
#app { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; }
.el-header { background-color: #545c64; padding: 0; }
.el-menu { border-bottom: none; }
.logo { font-size: 20px; font-weight: bold; }
.el-main { background-color: #f5f5f5; min-height: calc(100vh - 60px); padding: 0; }
</style>
