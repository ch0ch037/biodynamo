#include "/home/choolwe/biodynamo-v1.05/include/biodynamo.h"
#include <pybind11/pybind11.h>
#include <vector>

namespace py = pybind11;

PYBIND11_MODULE(bdm_bindings, m) {
  m.doc() = "BioDynaMo Python bindings for GUI";

  py::class_<bdm::Agent>(m, "Agent");

  // Bind Cell class (inherits from Agent)
  py::class_<bdm::Cell, bdm::Agent>(m, "Cell")
      .def(py::init<double>(), py::arg("diameter") = 30.0)
      .def("set_diameter", &bdm::Cell::SetDiameter)
      .def("get_diameter", &bdm::Cell::GetDiameter)
      .def("set_position", &bdm::Cell::SetPosition)
      .def("get_position", &bdm::Cell::GetPosition)
      .def("get_volume", &bdm::Cell::GetVolume)
      .def("divide", (bdm::Cell* (bdm::Cell::*)()) &bdm::Cell::Divide);

  // Bind ResourceManager class
  py::class_<bdm::ResourceManager>(m, "ResourceManager")
      .def("add_agent", &bdm::ResourceManager::AddAgent);

  // Bind Scheduler class
  py::class_<bdm::Scheduler>(m, "Scheduler")
      .def("simulate", &bdm::Scheduler::Simulate);

  // Bind Simulation class
  py::class_<bdm::Simulation>(m, "Simulation")
      .def_static("get_active", &bdm::Simulation::GetActive, py::return_value_policy::reference)
      .def("get_resource_manager", &bdm::Simulation::GetResourceManager, py::return_value_policy::reference)
      .def("get_scheduler", &bdm::Simulation::GetScheduler, py::return_value_policy::reference);
}