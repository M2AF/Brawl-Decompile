#include <so/so_module_accesser.h>
#include <so/posture/so_posture_module_impl.h>
void f1(soModuleAccesser* m, float a) { m->getPostureModule().setRot(&Vec3f(a, 0.0f, 0.0f), 0); }
void f2(soModuleAccesser* m, float a) { m->getPostureModule().setRot(&Vec3f(a, 0.0f, 0.0f), 0); }
void f3(soModuleAccesser* m, float a) { m->getPostureModule().setRot(&Vec3f(a, 0.0f, 0.0f), 0); }
