#include <so/so_module_accesser.h>
#include <so/posture/so_posture_module_impl.h>
void f1(soModuleAccesser* m, float a) { m->getPostureModule().setRot(&Vec3f(a, m->getPostureModule().getRot(0).m_y, 0.0f), 0); }
void f2(soModuleAccesser* m) { m->getPostureModule().setRot(&Vec3f(0.0f, 0.0f, 0.0f), 0); }
