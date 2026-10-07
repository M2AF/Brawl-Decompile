#include <so/so_module_accesser.h>
#include <so/posture/so_posture_module_impl.h>
void f1(soModuleAccesser* m, float a, float s) { m->getPostureModule().setRot(&Vec3f(a * (s > 0.0f ? -1.0f : 1.0f), 0.0f, 0.0f), 0); }
void f2(soModuleAccesser* m) { m->getPostureModule().setRot(&Vec3f(0.0f, 0.0f, 0.0f), 0); }
