import { request } from '@/utils'

const getOrderList = params => request.get("/activity/list", { params }); // 获取订单列表

export {
  getOrderList
}
