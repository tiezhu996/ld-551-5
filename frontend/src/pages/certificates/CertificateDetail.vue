<template>
  <section class="cert-page">
    <div v-loading="store.loading" class="cert-container" id="certificate">
      <div v-if="cert" class="certificate">
        <div class="cert-border">
          <div class="cert-header">
            <div class="cert-logo">
              <el-icon :size="44"><Trophy /></el-icon>
            </div>
            <h1 class="cert-header-title">结业证书</h1>
            <p class="cert-header-sub">CERTIFICATE OF COMPLETION</p>
          </div>
          <div class="cert-body">
            <p class="cert-text">兹证明</p>
            <h2 class="cert-name">{{ cert.user?.name }}</h2>
            <p class="cert-text">学员</p>
            <p class="cert-divider">已成功完成课程</p>
            <h3 class="cert-course">"{{ cert.course?.title }}"</h3>
            <p class="cert-divider">全部课时学习，达到结业标准</p>
            <div class="cert-info">
              <div class="cert-info-item">
                <span class="cert-info-label">课程讲师</span>
                <span class="cert-info-value">{{ cert.course?.instructor?.name }}</span>
              </div>
              <div class="cert-info-item">
                <span class="cert-info-label">课时总数</span>
                <span class="cert-info-value">{{ cert.course?.total_lessons }} 课时</span>
              </div>
              <div class="cert-info-item">
                <span class="cert-info-label">完成日期</span>
                <span class="cert-info-value">{{ formatDate(cert.issued_at) }}</span>
              </div>
            </div>
          </div>
          <div class="cert-footer">
            <div class="cert-sign">
              <div class="cert-sign-line"></div>
              <span>EduFlow 认证</span>
            </div>
            <div class="cert-no">
              <p>证书编号</p>
              <strong>{{ cert.certificate_no }}</strong>
            </div>
          </div>
          <div class="cert-seal">
            <div class="seal-inner">
              <span>EduFlow</span>
              <span>结业专用章</span>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="cert-actions">
      <el-button @click="$router.push('/dashboard/certificates')">返回列表</el-button>
      <el-button type="primary" @click="printCertificate">打印证书</el-button>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { Trophy } from '@element-plus/icons-vue'
import { useCertificateStore } from '@/stores/certificateStore'
import { formatDate } from '@/utils/format'
import type { Certificate } from '@/types/certificate'

const route = useRoute()
const store = useCertificateStore()
const cert = computed<Certificate | null>(() => store.certificate)

function printCertificate() {
  window.print()
}

onMounted(async () => {
  const id = Number(route.params.id)
  if (id) {
    await store.fetchCertificate(id)
  }
})
</script>

<style scoped>
.cert-page {
  min-height: 100vh;
  background: #e5e7eb;
  padding: 40px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
}

.cert-container {
  width: 100%;
  max-width: 960px;
}

.certificate {
  background: #fff;
  padding: 20px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.1);
}

.cert-border {
  position: relative;
  border: 8px double #14532d;
  padding: 60px 80px;
  min-height: 680px;
  display: flex;
  flex-direction: column;
}

.cert-header {
  text-align: center;
  margin-bottom: 48px;
}

.cert-logo {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: linear-gradient(135deg, #14532d, #166534);
  color: #fef3c7;
  margin-bottom: 20px;
}

.cert-header-title {
  margin: 0 0 8px;
  font-size: 42px;
  font-weight: 800;
  color: #14532d;
  letter-spacing: 12px;
}

.cert-header-sub {
  margin: 0;
  color: #65a30d;
  font-size: 14px;
  letter-spacing: 4px;
  font-weight: 600;
}

.cert-body {
  flex: 1;
  text-align: center;
}

.cert-text {
  margin: 0 0 12px;
  font-size: 18px;
  color: #374151;
}

.cert-name {
  margin: 0 0 12px;
  font-size: 56px;
  font-weight: 700;
  color: #92400e;
  font-family: 'STKaiti', 'KaiTi', '楷体', serif;
  letter-spacing: 8px;
}

.cert-divider {
  margin: 24px 0;
  font-size: 16px;
  color: #4b5563;
}

.cert-course {
  margin: 0;
  font-size: 32px;
  font-weight: 700;
  color: #1e3a8a;
  line-height: 1.4;
}

.cert-info {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  padding: 24px;
  background: #f9fafb;
  border-radius: 8px;
}

.cert-info-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.cert-info-label {
  font-size: 13px;
  color: #6b7280;
}

.cert-info-value {
  font-size: 16px;
  font-weight: 600;
  color: #111827;
}

.cert-footer {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-top: 48px;
  padding-top: 32px;
  border-top: 1px dashed #d1d5db;
}

.cert-sign {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.cert-sign-line {
  width: 180px;
  height: 1px;
  background: #111827;
}

.cert-sign span {
  font-size: 14px;
  color: #4b5563;
  letter-spacing: 2px;
}

.cert-no {
  text-align: right;
}

.cert-no p {
  margin: 0 0 4px;
  font-size: 12px;
  color: #6b7280;
}

.cert-no strong {
  font-size: 14px;
  color: #111827;
  font-family: 'Courier New', monospace;
}

.cert-seal {
  position: absolute;
  right: 100px;
  bottom: 140px;
  width: 140px;
  height: 140px;
  border-radius: 50%;
  border: 3px solid #dc2626;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0.75;
  transform: rotate(-12deg);
  background: rgba(254, 226, 226, 0.3);
}

.seal-inner {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  color: #dc2626;
  font-weight: 800;
}

.seal-inner span:first-child {
  font-size: 18px;
  letter-spacing: 1px;
}

.seal-inner span:last-child {
  font-size: 13px;
}

.cert-actions {
  display: flex;
  gap: 12px;
}

@media print {
  .cert-page {
    background: #fff;
    padding: 0;
  }
  .cert-actions {
    display: none;
  }
  .certificate {
    box-shadow: none;
    padding: 0;
  }
}
</style>
