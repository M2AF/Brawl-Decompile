#include <mt/mt_vector.h>
#include <so/posture/so_posture_module_impl.h>
#include <so/so_module_accesser.h>
#include <so/status/so_status_module_impl.h>
#include <so/work/so_work_manage_module_impl.h>
#include <types.h>

class ftMetaknightStatusUniqProcessSpecialSEnd : public soStatusUniqProcess {
public:
    ftMetaknightStatusUniqProcessSpecialSEnd() { }
    virtual ~ftMetaknightStatusUniqProcessSpecialSEnd() { }
    virtual void exitStatus(soModuleAccesser* moduleAccesser, int);
    virtual void execStatus(soModuleAccesser* moduleAccesser);
};

ftMetaknightStatusUniqProcessSpecialSEnd g_ftMetaknightStatusUniqProcessSpecialSEnd;

void ftMetaknightStatusUniqProcessSpecialSEnd::execStatus(soModuleAccesser* moduleAccesser) {
    int frames = moduleAccesser->getWorkManageModule().getInt(0x20000002);
    if (frames <= 0) {
        moduleAccesser->getPostureModule().setRot(&Vec3f(0.0f, 0.0f, 0.0f), 0);
    } else {
        float rotX = moduleAccesser->getPostureModule().getRot(0).m_x;
        float step = 2.0f * rotX / frames;
        moduleAccesser->getPostureModule().setRot(&Vec3f(rotX - step,
                                                         moduleAccesser->getPostureModule().getRot(0).m_y,
                                                         moduleAccesser->getPostureModule().getRot(0).m_z), 0);
    }
}

void ftMetaknightStatusUniqProcessSpecialSEnd::exitStatus(soModuleAccesser*, int) { }
