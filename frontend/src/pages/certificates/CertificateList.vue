<template>
  <section class="page">
    <div class="page-title">
      <h1>我的证书</h1>
      <el-button type="primary" @click="$router.push('/dashboard')">返回仪表盘</el-button>
    </div>
    <div v-loading="store.loading" class="grid cert-grid">
      <el-card v-for="cert in store.certificates" :key="cert.id" class="cert-card" shadow="hover">
        <div class="cert-preview" @click="openDetail(cert.id)">
          <div class="cert-badge">
            <el-icon :size="48"><Trophy /></el-icon>
          </div>
          <h3 class="cert-title">{{ cert.course?.title }}</h3>
          <p class="cert-holder">{{ cert.course?.instructor?.name }} 讲师课程</p>
          <div class="cert-date">
            <span>颁发日期：{{ formatDate(cert.issued_at) }}</span>
          </div>
          <div class="cert-no">
            <el-tag type="success" effect="plain">{{ cert.certificate_no }}</el-tag>
          </div>
        </div>
        <div class="cert-footer">
          <el-button type="primary" size="small" @click="openDetail(cert.id)">查看详情</el-button>
        </div>
      </el-card>
    </div>
    <el-empty v-if="!store.loading && store.certificates.length === 0" description="暂无证书，完成全部课程即可获得结业证书">
      <el-button type="primary" @click="$router.push('/courses')">去学习</el-button>
    </el-empty>
  </section>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { Trophy } from '@element-plus/icons-vue'
import { useCertificateStore } from '@/stores/certificateStore'
import { formatDate } from '@/utils/format'

const store = useCertificateStore()

function openDetail(id: number) {
  window.open(`/certificates/${id}`, '_blank')
}

onMounted(store.fetchCertificates)
</script>

<style scoped>
.cert-grid {
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
}

.cert-card {
  display: flex;
  flex-direction: column;
}

.cert-preview {
  cursor: pointer;
  padding: 20px;
  background: linear-gradient(135deg, #fef3c7 0%, #fde68a 50%, #fbbf24 100%);
  border-radius: 8px;
  border: 2px solid #f59e0b;
  text-align: center;
  transition: transform 0.2s;
}

.cert-preview:hover {
  transform: translateY(-2px);
}

.cert-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: #fff;
  color: #d97706;
  margin-bottom: 12px;
  box-shadow: 0 4px 12px rgba(217, 119, 6, 0.2);
}

.cert-title {
  margin: 0 0 8px;
  font-size: 18px;
  font-weight: 700;
  color: #92400e;
  line-height: 1.4;
}

.cert-holder {
  margin: 0 0 12px;
  color: #b45309;
  font-size: 13px;
}

.cert-date {
  margin-bottom: 12px;
  color: #78350f;
  font-size: 13px;
}

.cert-footer {
  margin-top: 16px;
  text-align: center;
}
</style>
